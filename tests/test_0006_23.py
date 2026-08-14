from src.svc_0006_23 import Rec_0006_23, Proc_0006_23, report_0006_23
def test_total_0006_23():
    assert Rec_0006_23(1, "a", qty=3, price_cents=100).total() > 0
def test_discount_0006_23():
    r = Rec_0006_23(2, "b", qty=2, price_cents=500)
    assert Proc_0006_23().discount(r, 10) >= 0
def test_report_0006_23():
    recs = [Rec_0006_23(k, str(k), qty=k, price_cents=100) for k in range(1, 5)]
    assert "repo=0006" in report_0006_23(recs)
