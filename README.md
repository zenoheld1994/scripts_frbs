# scripts_frbs
Scripts examples on how to do things in GCP
Run this for credentials
gcloud auth application-default login
enable Cloud Billing API
Cloud Billing API
Cloud Billing Budget API
enable shit
enable cloud build API

Then create the function
python 3.12
require authentication
IAM
instance based
auto scaling 0 to 2
ingreas all
memory 512 1 CPU
healtcheck tcp 8080 every 240S
initial delay 0s
timeout 240s
failureshold 1
 request 60 to 1



 revision 0 to 2 and check cpu boost
it can be taken from github
enable cloud pubsub
Create a pub sunb any name
google managed encruptin key
create eventarc
enable eventarc API 
enable cloud run admin API
stop-billing-412354	
createbilling account

must check for permissions for viewing billing
create budget
savings on
specific amonunt
target amunt
actions 
70 and 71 trigger on Forecasted
connect to a pub/sub topic
emails to admins
stopbilling
event provider cloud pub sub message published 
entry poing stop_billing
requirements
functions-framework==3.*
slackclient==2.9.4
google-api-python-client==2.131.0

Cloud Pub/Sub needs the role roles/iam.serviceAccountTokenCreator granted to service account service-137314996378@gcp-sa-pubsub.iam.gserviceaccount.com on this project to create identity tokens. You can change this later.

check if all projects inside the billing account have a budget
if not assign a budget to each one
and assign the pub sub to them base on the amount desired
pip install google-cloud-resource-manager
Cloud Resource Manager API


