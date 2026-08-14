from src.svc_0006_16 import Rec_0006_16, Proc_0006_16, report_0006_16
def test_total_0006_16():
    assert Rec_0006_16(1, "a", qty=3, price_cents=100).total() > 0
def test_discount_0006_16():
    r = Rec_0006_16(2, "b", qty=2, price_cents=500)
    assert Proc_0006_16().discount(r, 10) >= 0
def test_report_0006_16():
    recs = [Rec_0006_16(k, str(k), qty=k, price_cents=100) for k in range(1, 5)]
    assert "repo=0006" in report_0006_16(recs)
