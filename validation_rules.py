from usefulutils import config
import re
test_email= config.OWNER
ALLOWED_DOMAINS = config.DOMAINS_ALLOWED
PATTERN = r'^[A-Za-z][A-Za-z0-9]{0,20}$'

def _verify_owner_email(owner:str)->bool:
    if(_is_gmail(owner)):
        return True
    else:
        return False
# Function to verify if the email is listed in a particular place
# WE have to figure out how to get that list everywhere or so it is just loaded once.
def _is_in_list(owner:str)->bool:
    pass
def _is_gmail(owner:str)->bool:
    return True if owner.find(ALLOWED_DOMAINS)!=-1 else False

def _validate_name(project_id:str)-> bool:
    if re.match(PATTERN,project_id):
        if project_id[-1]!='-':
            return True
    else:
        return False
    






