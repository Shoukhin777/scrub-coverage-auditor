# Created and owned by Shoukhin.
import unittest
from tool import audit
def p(i="a",limit=200):return dict(id=i,max_age_seconds=limit)
def s(a=700,b=850,o="success",n=0,i="a"):return dict(pool=i,started_at=a,completed_at=b,outcome=o,errors=n)
def run(*scrubs,pools=None):return audit(dict(as_of=1000,pools=[p()] if pools is None else pools,scrubs=list(scrubs)))
class Tests(unittest.TestCase):
    def test_clean_boundary(self):self.assertTrue(run(s(b=800))["passed"])
    def test_stale(self):self.assertEqual(run(s(b=799))["pools"][0]["issues"],["stale"])
    def test_latest_failed(self):
        r=run(s(),s(900,950,"failed"));self.assertEqual(r["pools"][0]["issues"],["unsuccessful"])
    def test_multiple_issues(self):
        r=run(s(b=750,o="cancelled",n=3));self.assertEqual(r["pools"][0]["issues"],["unsuccessful","reported_errors","stale"])
    def test_missing(self):self.assertEqual(run()["pools"][0]["issues"],["missing"])
    def test_two_pools(self):self.assertFalse(run(s(),pools=[p(),p("b")])["passed"])
    def test_order(self):
        a,b=s(),s(900,950);self.assertEqual(run(a,b),run(b,a))
    def test_invalid(self):
        for ss in ((s(900,800),),(s(b=1001),),(s(n=True),),(s(o="unknown"),),(s(i="b"),),(s(),s())):
            with self.assertRaises(ValueError):run(*ss)
        with self.assertRaises(ValueError):run(pools=[p(),p()])
