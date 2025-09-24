import time
from datetime import datetime

file_path = "/data/output.txt"

while True:
    with open(file_path, "a") as f:
        f.write(f"{datetime.now()}: This is a log entry\n")
    print(f"Written at {datetime.now()}")
    time.sleep(5)
