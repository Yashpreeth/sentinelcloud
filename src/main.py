from datetime import datetime

def main():
    print("=" * 55)
    print("SentinelCloud - Cloud Security Posture Scanner")
    print("=" * 55)
    print(f"Scan started at: {datetime.now().isoformat(timespec='seconds')}")
    print("Status: Initial project setup completed successfully.")
    print("Next step: Add mock cloud resource security checks")

if __name__ == "__main__":
    main()