from collections import defaultdict

LOG_FILE = "sample_log.txt"
THRESHOLD = 1

def analyse_logs():
    failed_attempts = defaultdict(int)

    with open(LOG_FILE, "r") as file:
        for line in file:
            if "Failed password" in line:
                ip = line.strip().split()[-1]
                failed_attempts[ip] += 1

    print("Suspicious IP addresses:\n")

    for ip, count in failed_attempts.items():
        if count >= THRESHOLD:
            print(f"{ip} - {count} failed login attempts")

if __name__ == "__main__":
    analyse_logs()
