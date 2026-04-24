from datetime import datetime

print("System OK")

timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S.%f")
with open("system.log", "a") as log:
    log.write(f"System started at {timestamp}\n")