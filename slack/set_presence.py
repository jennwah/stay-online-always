import os
import sys
import requests


def set_presence_active():
    token = os.environ.get("SLACK_USER_TOKEN")
    if not token:
        print("Error: SLACK_USER_TOKEN environment variable is not set")
        sys.exit(1)

    response = requests.post(
        "https://slack.com/api/users.setPresence",
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
        },
        json={"presence": "auto"},
    )

    data = response.json()
    if data.get("ok"):
        print("Presence set to active")
    else:
        print(f"Failed to set presence: {data.get('error', 'unknown error')}")
        sys.exit(1)


if __name__ == "__main__":
    set_presence_active()
