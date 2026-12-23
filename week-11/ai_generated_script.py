# Deliberately flawed AI-style example for classroom review.
# This script reads a local JSON file of host records and prints a summary.
# No network access or external API is required.
import json

def summarize_hosts(filename):
    with open(filename, encoding="utf-8") as stream:
        data = json.load(stream)
    hosts = data["hosts"]
    online = sum(1 for host in hosts if host["status"] == "online")
    percent = (online / len(hosts)) * 100
    print(f"Online: {online}/{len(hosts)} ({percent:.1f}%)")

if __name__ == "__main__":
    summarize_hosts("host_records.json")
