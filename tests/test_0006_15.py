from src.svc_0006_15 import Rec_0006_15, Proc_0006_15, report_0006_15
def test_total_0006_15():
    assert Rec_0006_15(1, "a", qty=3, price_cents=100).total() > 0
def test_discount_0006_15():
    r = Rec_0006_15(2, "b", qty=2, price_cents=500)
    assert Proc_0006_15().discount(r, 10) >= 0
def test_report_0006_15():
    recs = [Rec_0006_15(k, str(k), qty=k, price_cents=100) for k in range(1, 5)]
    assert "repo=0006" in report_0006_15(recs)
