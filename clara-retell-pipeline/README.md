
# Clara AI Retell Automation Pipeline

This project converts demo and onboarding call transcripts into Retell agent configurations.

Pipeline:
Demo Call -> Memo JSON -> Agent v1
Onboarding Call -> Update Memo -> Agent v2 -> Changelog

## Run

cd scripts

python extract_demo.py
python generate_agent.py
python update_onboarding.py
python generate_agent_v2.py
python changelog.py

Outputs will appear in:

outputs/accounts/
