from google.cloud import resourcemanager_v3
from usefulutils import config
from validation_rules import _validate_name
import random
import string
from google.iam.v1 import policy_pb2, iam_policy_pb2


cloud_client = resourcemanager_v3.ProjectsClient()

# config.PROJECT_ID
project_name = "exampleproject0"
OWNER_LABEL = str(config.LABEL_OWNER)
exception = config.EXCEPTIONS
default_role = config.ROLES

def _create_project(project_name:str,user:str):
    if(_validate_name(project_name)):
        suffix = ''.join(random.choices(string.ascii_lowercase + string.digits, k=6))
        print(suffix)
        user = user.split("@")
        project = resourcemanager_v3.Project(
            project_id = project_name + "-" + suffix,
            display_name = project_name,
            labels = {
                "owner" : "x" #FALTA ESTO
                }
        )
        request = resourcemanager_v3.CreateProjectRequest(project=project)
        response = cloud_client.create_project(request=request)
        return response

    else:
        return "Unsuccesful creation"

# def _enable_services():
def _get_project(project_id:str):
    request = resourcemanager_v3.GetProjectRequest(
        name = config.PROJECT_PREFIX + project_id
    )
    response = cloud_client.get_project(request=request)
    return response

def add_project_editor(project:resourcemanager_v3.Project):
    client = resourcemanager_v3.ProjectsClient()

    resource = project.name
    member = config.EXCEPTIONS
    role = "roles/editor"

    # Get current policy
    policy = client.get_iam_policy(request={"resource": resource})

    # Look for existing owner binding
    binding = None
    for b in policy.bindings:
        if b.role == role:
            binding = b
            break

    if binding:
        if member not in binding.members:
            binding.members.append(member)
    else:
        policy.bindings.append(
            policy_pb2.Binding(role=role, members=[member])
        )

    # Update policy
    response = client.set_iam_policy(
        request={
            "resource": resource,
            "policy": policy,
            "update_mask" :  {"paths": ["bindings"]},
        }
    )
    return response 
    
project_obj=_get_project("ALGO")

print(add_project_editor(project_obj))
