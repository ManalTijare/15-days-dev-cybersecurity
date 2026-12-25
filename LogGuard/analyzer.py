"""Display events and calculate basic authentication statistics."""


def heading(title):
    """Use the same heading style for menus and results."""
    print("\n" + "=" * 46)
    print(title.center(46))
    print("=" * 46)


def safe_text(value):
    """Escape terminal control characters in untrusted fields."""
    return "".join(char if char.isprintable() else repr(char)[1:-1]
                   for char in str(value))


def display_logs(logs, title="All security events"):
    """Show every matching row and its count."""
    heading(title)
    if logs.empty:
        print("No records to display.")
    else:
        formats = [safe_text] * len(logs.columns)
        print(logs.to_string(index=False, formatters=formats))
    print(f"Total records: {len(logs)}")


def login_records(logs, outcome):
    """Compare labels case-insensitively while preserving raw values."""
    event = logs["event_type"].str.strip().str.upper()
    status = logs["status"].str.strip().str.upper()
    return logs[(event == "LOGIN") & (status == outcome)]


def successful_logins(logs):
    """Return only successful authentication attempts."""
    return login_records(logs, "SUCCESS")


def failed_logins(logs):
    """Return only unsuccessful authentication attempts."""
    return login_records(logs, "FAILED")


def generate_summary(logs):
    """Use only recognized login outcomes for the two rates."""
    successes = len(successful_logins(logs))
    failures = len(failed_logins(logs))
    attempts = successes + failures
    users = logs["username"].replace("", None).nunique()
    addresses = logs["ip_address"].replace("", None).nunique()

    heading("Security summary")
    counts = {
        "Total security events": len(logs),
        "Successful logins": successes,
        "Failed logins": failures,
        "Other events": len(logs) - attempts,
        "Unique users": users,
        "Unique IP addresses": addresses,
    }
    for label, count in counts.items():
        print(f"{label:<25} : {count}")
    success_rate = successes / attempts if attempts else 0
    failure_rate = failures / attempts if attempts else 0
    print(f"Login success rate        : {success_rate:.2%}")
    print(f"Login failure rate        : {failure_rate:.2%}")
    if not attempts:
        print("No successful or failed login attempts.")
