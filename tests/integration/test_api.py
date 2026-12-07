import pytest
from fastapi.testclient import TestClient

from repayment.api import app

client = TestClient(app)


def test_health_check_responds():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


@pytest.mark.parametrize("query", ["", "?as_of=yesterday"])
def test_overdue_report_needs_a_valid_date(query):
    assert client.get(f"/reports/overdue{query}").status_code == 422
