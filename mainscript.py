
#create requirements.txt or pyproject.toml
#you can create it in environment managers manually
#pip freeze > requiremen-- Source - https://stackoverflow.com/a/49112322


from google.cloud import billing_v1
from google.cloud.billing import budgets_v1
from usefulutils import config
from google.type import money_pb2
from validation_rules import _verify_owner_email


# PROJECT_ID = google.auth.default()[1]
PROJECT_ID_UNIQUE = config.PROJECT_ID
PROJECT_ID = config.PROJECT_PREFIX + PROJECT_ID_UNIQUE
PUB_SUB_NAME = PROJECT_ID + config.TOPICS_STRING + config.PUB_SUB_NAME
CURRENCY = config.CURRENCY
AMOUNT = int(config.AMOUNT)
# OWNER_STRING= _verify_owner_email(config.OWNER)
#REMOVE
OWNER_STRING = str(config.OWNER)
OWNER_LABEL = str(config.LABEL_OWNER)
BUDGET_PREFIX = config.BUDGET_PREFIX_NAME

# print(OWNER_STRING)

billing_client = billing_v1.CloudBillingClient()
budget_client = budgets_v1.BudgetServiceClient()

def _is_billing_enabled(project_name: str)->bool:
    project_billing_info = billing_client.get_project_billing_info(name=project_name)
    return project_billing_info.billing_enabled

def _get_billing_accounts(project_name:str)->list:
    request = billing_v1.ListBillingAccountsRequest(
    )
    project_billing_account_list = billing_client.list_billing_accounts(request=request)
    # json.load(project_billing_account_list)
    response=[]
    for billing_accounts in project_billing_account_list:
        response.append(billing_accounts)
    return response

def _list_projects_in_billing_account(billing_account:str):
    request = billing_v1.ListProjectBillingInfoRequest(
        name = billing_account,
    )
    projects = billing_client.list_project_billing_info(request=request)
   # response = []
    #for project in projects:
        #response.append(project)

    return projects
#has budgetss
#it requires the scope of the project
def _get_budgets(billing_account:str,project_id:str)->list:
    all_budgets =  budget_client.list_budgets(request = {'parent':billing_account , 'scope':project_id})
    response = list(all_budgets)
    return response
def _update_budget_default(budget_obj:budgets_v1.Budget,project_id:str):
    budget_obj.notifications_rule = _create_budget_default_notifications()
    budget_obj.threshold_rules = _create_budget_default_thresholds()
    budget_obj.budget_filter = _create_budget_default_budget_filter(project_id)
    budget_obj.amount = _create_budget_default_amount()
    request = budgets_v1.UpdateBudgetRequest(
        budget = budget_obj
    )
    response = budget_client.update_budget(request=request)
    return response

def _update_budget(budget_obj:budgets_v1.Budget,project_id:str):
    
    if not getattr(budget_obj, "notifications_rule", None):
        budget_obj= _create_budget_default_notifications(budget_obj)
    if not getattr(budget_obj, "threshold_rules", None):
        budget_obj= _create_budget_default_thresholds(budget_obj)
    
    request = budgets_v1.UpdateBudgetRequest(
        budget = budget_obj
    )
    response = budget_client.update_budget(request=request)
    return response
def _create_budget_default_budget_filter(project_id:str):
    budget_filter = budgets_v1.Filter(
            projects = [project_id],
            labels = {
                OWNER_LABEL : [OWNER_STRING]
                }
        )
    return budget_filter
def _create_budget_default_notifications():
    notifications_rule = budgets_v1.NotificationsRule(
        pubsub_topic = PUB_SUB_NAME,
        schema_version = config.PUB_SUB_SCHEMA_VERSION
    )
    return notifications_rule
def _create_budget_default_thresholds():
    #maybe a for based on the thresholds
    threshold_rules = []
    threshold_rules_iterate = config.THRESHOLD.split(",")
    for threshold_rule in threshold_rules_iterate:
        threshold_rules.append(
            budgets_v1.ThresholdRule(
            threshold_percent=float(threshold_rule),   
            spend_basis=budgets_v1.ThresholdRule.Basis.FORECASTED_SPEND
            )
        )
    return threshold_rules
    
def _create_budget_default_amount():
    amount = budgets_v1.BudgetAmount(
        specified_amount = money_pb2.Money(
            currency_code = CURRENCY,
            units = AMOUNT
        )
    )
    return amount

def _create_budget(billing_account:str,project_id:str)->budgets_v1.Budget:
    budget_obj = budgets_v1.Budget(
        display_name = BUDGET_PREFIX+project_id,
        budget_filter = _create_budget_default_budget_filter(config.PROJECT_PREFIX+project_id),
        amount = _create_budget_default_amount(),
        threshold_rules = _create_budget_default_thresholds(),
        notifications_rule = _create_budget_default_notifications()
    )
    request = budgets_v1.CreateBudgetRequest(
        parent = billing_account,
        budget = budget_obj
    )
    response = budget_client.create_budget(request=request)
    return response
def _delete_budgets(budgets:list)->list:
    response = []
    for budget in budgets:
        request = budgets_v1.DeleteBudgetRequest(
            name = budget.name
        )
        response.append(budget_client.delete_budget(request=request))
    return response
    
#def createbudget
#def attach pubsub
#budgetsacquired = _get_budgets(config.AUXILIAR,PROJECT_ID)
#print(_delete_budgets(budgetsacquired))
# response = _create_budget(config.AUXILIAR,PROJECT_ID_UNIQUE)
# print(response)

