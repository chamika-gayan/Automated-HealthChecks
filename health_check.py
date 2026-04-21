from netmiko import ConnectHandler
import datetime
import time
import os
from dotenv import load_dotenv

load_dotenv()

ios_device = {
    'device_type': os.getenv('DEVICE_TYPE'),
    'host': os.getenv('HOST'),
    'username': os.getenv('USERN'),
    'password': os.getenv('PASS'),
    'port': int(os.getenv('PORT', 22)),
}

# Commands used to measure the live health of the router
health_commands = [
    'show version brief',
    'show platform',
    'show processes cpu | inc CPU',
    'show memory summary',
    'show interfaces brief',
    'show ip interface brief',
    'show ip route summary',
]

# How often (in seconds) to re-poll the device
POLL_INTERVAL = int(os.getenv('POLL_INTERVAL', 30))


def run_health_check(net_connect):
    stamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    report = [f"===== Health Check @ {stamp} =====\n"]

    for cmd in health_commands:
        try:
            output = net_connect.send_command(cmd)
            report.append(f"--- {cmd} ---\n{output}\n")
        except Exception as cmd_err:
            report.append(f"--- {cmd} ---\n[ERROR] {cmd_err}\n")

    return "\n".join(report)


log_name = f"health_{datetime.datetime.now().strftime('%Y-%m-%d_%H-%M')}.log"

try:
    with ConnectHandler(**ios_device) as net_connect:
        print(f"Connected to {ios_device['host']}")
        print(f"Logging to: {log_name}")
        print(f"Polling every {POLL_INTERVAL} seconds. Press Ctrl+C to stop.\n")

        with open(log_name, 'a') as f:
            while True:
                report = run_health_check(net_connect)
                print(report)
                f.write(report + "\n")
                f.flush()
                time.sleep(POLL_INTERVAL)

except KeyboardInterrupt:
    print("\nStopped by user.")
except Exception as e:
    print(f"Failed: {e}")

