# Cisco Automation Scripts

A small collection of Python scripts for connecting to a Cisco device and running **real-time status health checks** against it, built against the public **Cisco DevNet IOS XR Always-On Sandbox**. This repository holds academic work exploring network automation with [Netmiko](https://github.com/ktbyers/netmiko).

---

## Contents

| File | Description |
| --- | --- |
| `health_check.py` | Connects to the device and polls a set of operational `show` commands (CPU, memory, interfaces, routes, platform state) on a loop, printing each report to the console and appending it to a timestamped log file like `health_YYYY-MM-DD_HH-MM.log`. |
| `health_2026-04-10_18-04.log` | A sample health check log produced by `health_check.py`. |

---

## Requirements

* Python 3.8+
* [Netmiko](https://pypi.org/project/netmiko/)
* [python-dotenv](https://pypi.org/project/python-dotenv/)

Install dependencies:

```
pip install netmiko python-dotenv
```

---

## Target Device

These scripts target Cisco's public sandbox:

* **Host:** `sandbox-iosxr-1.cisco.com`
* **Port:** `22` (SSH)
* **Platform:** Cisco IOS XR

You'll need a free Cisco DevNet account to obtain valid sandbox credentials. See the [Cisco DevNet Sandbox page](https://devnetsandbox.cisco.com/) for current login details.

Create a `.env` file in the project root with the following variables:

```
DEVICE_TYPE=cisco_xr
HOST=sandbox-iosxr-1.cisco.com
USER=<sandbox-username>
PASS=<sandbox-password>
PORT=22
POLL_INTERVAL=30
```

`POLL_INTERVAL` is the number of seconds between health check iterations (default: 30).

---

## Usage

### Run real-time health checks

```
python health_check.py
```

On success, the script prints a health report to the console every `POLL_INTERVAL` seconds and appends the same report to a new file named `health_<timestamp>.log` in the current working directory. Press `Ctrl+C` to stop.

Each iteration collects:

* `show version brief` — software version and uptime
* `show platform` — line card / RP state
* `show processes cpu | inc CPU` — CPU utilization
* `show memory summary` — memory usage
* `show interfaces brief` — interface line/protocol state
* `show ip interface brief` — L3 addressing and status
* `show ip route summary` — routing table size

---

## Purpose

This repository is a personal academic workspace — nothing here is production-grade. It exists to document my learning around SSH-based network automation with Python and Netmiko, specifically around polling a live Cisco router for operational health data.

---

## License

No license specified. All content is for personal academic use.

