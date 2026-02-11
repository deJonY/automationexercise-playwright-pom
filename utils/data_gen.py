import time

def unique_email(prefix="user"):
    return f"{prefix}_{int(time.time()*1000)}@mail.test"
