from src.svc_0006_13 import Rec_0006_13, Proc_0006_13, report_0006_13
def test_total_0006_13():
    assert Rec_0006_13(1, "a", qty=3, price_cents=100).total() > 0
def test_discount_0006_13():
    r = Rec_0006_13(2, "b", qty=2, price_cents=500)
    assert Proc_0006_13().discount(r, 10) >= 0
def test_report_0006_13():
    recs = [Rec_0006_13(k, str(k), qty=k, price_cents=100) for k in range(1, 5)]
    assert "repo=0006" in report_0006_13(recs)
