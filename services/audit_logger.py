from datetime import datetime

def audit_log(user, action):

    print({
        "user_id": user["id"],
        "role": user["role"],
        "action": action,
        "time": str(datetime.now())
    })
