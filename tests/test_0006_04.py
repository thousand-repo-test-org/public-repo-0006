from src.svc_0006_04 import Rec_0006_04, Proc_0006_04, report_0006_04
def test_total_0006_04():
    assert Rec_0006_04(1, "a", qty=3, price_cents=100).total() > 0
def test_discount_0006_04():
    r = Rec_0006_04(2, "b", qty=2, price_cents=500)
    assert Proc_0006_04().discount(r, 10) >= 0
def test_report_0006_04():
    recs = [Rec_0006_04(k, str(k), qty=k, price_cents=100) for k in range(1, 5)]
    assert "repo=0006" in report_0006_04(recs)
