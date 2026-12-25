
import json
import os
import urllib.request
import urllib.error


def send_report():
    api_url = os.environ.get("DEVSECOPS_API_URL")
    api_token = os.environ.get("DEVSECOPS_API_TOKEN")

    if not api_url or not api_token:
        raise ValueError("API URL or API token is missing")

    # Read consolidated security report
    with open("consolidated-report.json", "r", encoding="utf-8") as file:
        report = json.load(file)

    # Prepare data for Flask backend
    payload = {
        "repository": os.environ.get("GITHUB_REPOSITORY", "unknown"),
        "branch": os.environ.get("GITHUB_REF_NAME", "unknown"),
        "commit_sha": os.environ.get("GITHUB_SHA", "unknown"),
        "findings": report.get("findings", [])
    }

    data = json.dumps(payload).encode("utf-8")

    # Prepare secure API request
    request = urllib.request.Request(
        api_url,
        data=data,
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_token}"
        },
        method="POST"
    )

    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            result = json.loads(response.read().decode("utf-8"))

            print("Report successfully sent to Flask backend!")
            print("Scan ID:", result.get("scan_id"))
            print("Findings saved:", result.get("findings_saved"))

    except urllib.error.HTTPError as error:
        print("API request failed with status:", error.code)
        print(error.read().decode("utf-8"))
        raise

    except urllib.error.URLError as error:
        print("Unable to connect to Flask backend:", error.reason)
        raise


if __name__ == "__main__":
    send_report()
