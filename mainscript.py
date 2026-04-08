# run
# python -m venv venv 
#then activate
#then in Vs studio 
#go to the python tab and expand
#check you have the env
#Command Palette: run Python: Select Interpreter and choose from the list
#create requirements.txt or pyproject.toml
#you can create it in environment managers manually
#pip freeze > requiremen-- Source - https://stackoverflow.com/a/49112322


from google.cloud import billing_v1
from google.cloud.billing import budgets_v1
import base64
import json
import google.auth
from usefulutils import config

# PROJECT_ID = google.auth.default()[1]
PROJECT_ID = config.PROJECT_PREFIX+config.PROJECT_ID

billing_client = billing_v1.CloudBillingClient()

def _is_billing_enabled(project_name: str)->bool:
    project_billing_info = billing_client.get_project_billing_info(name=project_name)
    return project_billing_info.billing_enabled

def _get_billing_accounts(project_name:str):
    request = billing_v1.ListBillingAccountsRequest(
        #name=project_name
    )
    project_billing_account_list = billing_client.list_billing_accounts(request=request)
    # json.load(project_billing_account_list)
    response=[]
    for billing_accounts in project_billing_account_list:

        response.append(
            {
                "name" : billing_accounts.name,
                "display_name" : billing_accounts.display_name,
                "currency_code" : billing_accounts.currency_code
                }
            )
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
def _get_budget(billing_account:str):
    # project_billing_info = billing_client.get_project_billing_info(name=project_name)
    billing_client = budgets_v1.BudgetServiceClient()
    all_budgets =  billing_client.list_budgets(request = {'parent':billing_account })
    response =[]
    #this can be put in config JSON
   
    for budget in all_budgets:
        response.append({
            "name":budget.name,
            "display_name": budget.display_name,
            "budget_filter": budget.budget_filter,
            "amount": budget.amount,
            "notifications_rule": budget.notifications_rule , 
            "etag": budget.etag,
            "thresholds": budget.threshold_rules
        })


    return response



#def createbudget
#def attach pubsub

# response = _get_billing_accounts(PROJECT_ID)
# print(response[2]["name"])
# print(response)
#print(response)
# print(response)
auxiliar= "billingAccounts/01ACAE-C95373-E35A34"
# print(_list_projects_in_billing_account(response[0]["name"]))
# print(_list_projects_in_billing_account(auxiliar))
respuesta = _get_budget(auxiliar)
print(respuesta[0]["notifications_rule"].pubsub_topic)

