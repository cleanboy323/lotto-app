import json
import os
import time
import urllib.request
from datetime import datetime, timezone

DATA_FILE = "lotto-data.json"
API_URL = "https://www.dhlottery.co.kr/common.do?method=getLottoNumber&drwNo={}"


def fetch_round(drw_no: int):
    req = urllib.request.Request(
        API_URL.format(drw_no),
        headers={"User-Agent": "Mozilla/5.0"}
    )
    with urllib.request.urlopen(req, timeout=10) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
    else:
        data = {"updatedAt": None, "latestRound": 0, "draws": []}

    draws = data.get("draws", [])
    latest = int(data.get("latestRound", 0))
    next_round = latest + 1
    added = 0

    while True:
        try:
            res = fetch_round(next_round)
        except Exception as e:
            print(f"Round {next_round} fetch error: {e}")
            break

        if res.get("returnValue") != "success":
            print(f"Reached end at round {next_round - 1}.")
            break

        nums = sorted([
            int(res["drwtNo1"]),
            int(res["drwtNo2"]),
            int(res["drwtNo3"]),
            int(res["drwtNo4"]),
            int(res["drwtNo5"]),
            int(res["drwtNo6"]),
        ])
        draws.append({
            "drwNo": next_round,
            "date": res.get("drwNoDate", ""),
            "nums": nums,
        })
        latest = next_round
        next_round += 1
        added += 1
        time.sleep(0.08)

    if added > 0:
        data["updatedAt"] = datetime.now(timezone.utc).isoformat()
        data["latestRound"] = latest
        data["draws"] = draws
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        print(f"Added {added} new round(s). Latest round: {latest}")
    else:
        print("No new rounds found.")


if __name__ == "__main__":
    main()
