failed_attempts = {}
blocked_ips = set()

FAILED_LIMIT = 5
BLOCKED_IPS_FILE = "blocked_ips.log"


def record_blocked_ip(ip):
    with open(BLOCKED_IPS_FILE, "a") as file:
        file.write(ip + "\n")


def analyze_log(line):
    parts = line.split("-")
    
    if len(parts) < 4:
        return None

    ip = parts[2].strip()
    status = parts[3].strip()

    # If IP already blocked
    if ip in blocked_ips:
        return f"⛔ BLOCKED IP DETECTED AGAIN: {ip}"

    # Track failed logins
    if status == "FAIL":
        failed_attempts[ip] = failed_attempts.get(ip, 0) + 1

        if failed_attempts[ip] >= FAILED_LIMIT:
            blocked_ips.add(ip)
            record_blocked_ip(ip)
            return f"🚨 BRUTE FORCE ATTACK DETECTED FROM {ip}"

    return None