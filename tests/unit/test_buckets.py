import pytest

from repayment.buckets import dpd_bucket


@pytest.mark.parametrize(
    ("days", "bucket"),
    [
        (0, "current"),
        (1, "1-30"),
        (30, "1-30"),
        (31, "31-60"),
        (60, "31-60"),
        (61, "61-90"),
        (90, "61-90"),
        (91, "90+"),
    ],
)
def test_bucket_boundaries(days, bucket):
    assert dpd_bucket(days) == bucket


def test_negative_days_are_rejected():
    with pytest.raises(ValueError):
        dpd_bucket(-1)
