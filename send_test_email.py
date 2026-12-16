"""Send one fake email from sample_data/emails.json to the Zapier webhook.

Zapier answers at once with {"status": "success", ...}; the drafted reply
appears a few seconds later as a new row in the "email_replies" table.

Usage: python3 send_test_email.py <WEBHOOK_URL> <email_index 0-3>
"""
import json
import sys
import urllib.request
from pathlib import Path

url, idx = sys.argv[1], int(sys.argv[2])
emails = json.loads((Path(__file__).parent / "sample_data" / "emails.json").read_text())
req = urllib.request.Request(
    url,
    data=json.dumps(emails[idx]).encode(),
    headers={"Content-Type": "application/json"},
)
with urllib.request.urlopen(req, timeout=30) as resp:
    print(resp.status, resp.read().decode())
