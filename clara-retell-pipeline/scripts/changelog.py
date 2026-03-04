
import os

accounts_dir="../outputs/accounts"
log_dir="../changelog"

os.makedirs(log_dir,exist_ok=True)

for account in os.listdir(accounts_dir):
    log=f"""Account {account}

Version update:
v1 -> generated from demo call
v2 -> updated after onboarding
"""

    with open(f"{log_dir}/{account}.md","w") as f:
        f.write(log)

print("Changelog created")
