import json
import os
from datetime import datetime, timezone

import gspread

info = json.loads(os.environ["SA_JSON"])
gc = gspread.service_account_from_dict(info)
sh = gc.open_by_key(os.environ["SHEET_ID"])

try:
    ws = sh.worksheet("runs")
except gspread.WorksheetNotFound:
    ws = sh.add_worksheet(title="runs", rows=200, cols=3)
    ws.append_row(["utc_time", "started_by", "run_number"])

now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S")
event = os.environ.get("GITHUB_EVENT_NAME", "local")
number = os.environ.get("GITHUB_RUN_NUMBER", "0")

ws.append_row([now, event, number])
print("row added:", now, event, number)
print("rows in runs tab:", len(ws.get_all_values()))
