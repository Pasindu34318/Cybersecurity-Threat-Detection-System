import time
import random

ips = ["192.168.1.10", "10.0.0.5", "172.16.0.3", "203.0.113.9"]

def generate_logs():
    with open("logs.txt", "a") as f:
        while True:
            ip = random.choice(ips)
            status = random.choice(["SUCCESS", "FAIL"])

            log = f"{time.ctime()} - LOGIN - {ip} - {status}\n"
            f.write(log)
            print(log.strip())

            time.sleep(1)

generate_logs()