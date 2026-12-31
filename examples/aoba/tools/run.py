"""青葉書店の固定データと SQL を使う、外部接続のない実習。"""

import argparse
import csv
import sqlite3
from contextlib import closing
from datetime import date
from pathlib import Path

from attest import attest

ROOT = Path(__file__).resolve().parents[1]


def execute(day, sql, audit_log):
    with closing(sqlite3.connect(":memory:")) as db:
        db.execute("CREATE TABLE register_log (event_id TEXT, day TEXT, kind TEXT, amount_yen INTEGER)")
        with (ROOT / "data/register.csv").open(encoding="utf-8", newline="") as f:
            records = csv.DictReader(f)
            db.executemany(
                "INSERT INTO register_log VALUES (:event_id, :day, :kind, :amount_yen)",
                records,
            )
        trace = []
        db.set_trace_callback(trace.append)
        result = db.execute(sql, {"day": day}).fetchone()[0]
        job_id = len(audit_log) + 1
        audit_log[job_id] = {"executed_sql": trace[-1], "result": result}
        return {"job_id": job_id, **audit_log[job_id]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("day", type=date.fromisoformat)
    parser.add_argument("--demo", choices=["sql", "result"], help="不一致を再現する")
    args = parser.parse_args()
    day = args.day.isoformat()
    approved = (ROOT / "tools/net-sales.sql").read_text(encoding="utf-8").strip()
    audit_log = {}
    sql = approved.replace("-amount_yen", "0") if args.demo == "sql" else approved
    receipt = execute(day, sql, audit_log)
    if args.demo == "result":
        receipt["result"] += 1
    verdict = attest(receipt, day, approved, audit_log)
    if verdict["ok"]:
        print(f"{day} の日別純売上は {receipt['result']:,} 円です（教材内の照合に成功）。")
        return 0
    print(f"照合失敗。{verdict['reason']}。")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
