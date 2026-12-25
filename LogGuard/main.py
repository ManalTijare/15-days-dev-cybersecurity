"""Interactive entry point for LogGuard."""

from datetime import datetime

from analyzer import (display_logs, failed_logins, generate_summary, heading,
                      successful_logins)
from log_reader import load_logs


def display_menu():
    """Print the available actions."""
    heading("LOGGUARD")
    print("Security Log Analysis System".center(46))
    print("""
1. Load Security Logs
2. Display All Logs
3. Display Successful Login Records
4. Display Failed Login Records
5. Generate Security Summary
6. Exit Application""")
    print("=" * 46)


def main():
    """Keep the last successfully imported dataset in memory."""
    logs = None
    while True:
        display_menu()
        choice = input("Enter your choice: ").strip()
        if choice == "6":
            break
        if choice == "1":
            path = input("Local CSV path [Enter for sample_logs.csv]: ")
            try:
                logs = load_logs(path.strip())
            except (OSError, ValueError) as error:
                message = str(error) if isinstance(error, ValueError) else (
                    "Cannot read the file. Check the path and permissions.")
                print(f"Load failed: {message}")
                if logs is not None:
                    print("Previous records are still loaded.")
            else:
                now = datetime.now()
                print(f"Loaded {len(logs)} records at {now:%H:%M:%S}.")
        elif choice not in ("2", "3", "4", "5"):
            print("Please enter a number from 1 to 6.")
        elif logs is None:
            print("Load a CSV first using option 1.")
        elif choice == "2":
            display_logs(logs)
        elif choice == "3":
            display_logs(successful_logins(logs), "Successful logins")
        elif choice == "4":
            display_logs(failed_logins(logs), "Failed logins")
        else:
            generate_summary(logs)


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print()
    print("LogGuard closed. Goodbye!")
