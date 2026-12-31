"""青葉書店の実習専用。監査記録と承認済みの SQL は信頼できると仮定する。"""

from datetime import date


def attest(receipt, day, approved_sql, audit_log):
    job = audit_log.get(receipt.get("job_id"))
    if job is None:
        return {"ok": False, "reason": "実行記録が見つかりません"}
    # この教材ではパラメータは ISO 日付1個。実行側とは独立に展開する。
    canonical = date.fromisoformat(day).isoformat()
    expected_sql = approved_sql.replace(":day", f"'{canonical}'")
    if job["executed_sql"] != expected_sql or receipt.get("executed_sql") != expected_sql:
        return {"ok": False, "reason": "実行したSQLが指定の計算と一致しません"}
    if type(receipt.get("result")) is not int or receipt["result"] != job["result"]:
        return {"ok": False, "reason": "表示する値が実行記録と一致しません"}
    return {"ok": True}
