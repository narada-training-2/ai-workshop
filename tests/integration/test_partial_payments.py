from fastapi.testclient import TestClient

from repayment.api import app

client = TestClient(app)


def test_api_shows_only_the_open_amount_of_partly_paid_loans():
    response = client.get("/reports/overdue", params={"as_of": "2026-11-30"})
    assert response.status_code == 200
    report = {row["loan_id"]: row for row in response.json()}
    assert report["LN-003"]["overdue_amount"] == 900_000
    assert report["LN-005"]["overdue_amount"] == 750_000
