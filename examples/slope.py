import json
import os
import sys
from urllib.request import Request, urlopen

TOKEN = os.environ.get("APIFY_TOKEN")
if not TOKEN:
    sys.exit("Set APIFY_TOKEN to your Apify API token (https://console.apify.com/settings/integrations).")

url = (
    "https://api.apify.com/v2/acts/"
    "incomplete-ideas~nz-site-slope/run-sync-get-dataset-items"
)
payload = {
    "points": [{"lat": -36.94, "lon": 174.65, "label": "Titirangi"}],
    "radius_m": 20,
}
request = Request(url, data=json.dumps(payload).encode(), headers={
    "Authorization": f"Bearer {TOKEN}",
    "Content-Type": "application/json",
})
with urlopen(request, timeout=300) as response:
    print(json.dumps(json.load(response), indent=2))
