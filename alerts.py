def send_alert(message):
    print("\n==============================")
    print("🚨 SECURITY ALERT")
    print(message)
    print("==============================\n")

    # Save alerts to file
    with open("alerts.log", "a") as f:
        f.write(message + "\n")