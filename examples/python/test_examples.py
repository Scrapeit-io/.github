import unittest
from decimal import Decimal

from allegro_totals import shortlist
from amazon_prices import price_changes
from google_rank import rank_pair


class Examples(unittest.TestCase):
    def test_exact_and_host(self):
        target = "https://example.com/p"
        hits = [(7, target+"#top"), (5, target+"?a=1"), (1, target+".html"),
                (2, "https://shop.example.com/p"), (0, target)]
        result = rank_pair({"organic_results": [
            {"link": u, "position": n} for n, u in hits]}, target)
        self.assertEqual(result, dict(host=1, target=7, winning_url=target+".html"))

    def test_no_rank(self):
        self.assertEqual(rank_pair({"organic_results": []}, "https://example.com/p"),
                         dict(host=None, target=None, winning_url=None))

    def test_no_fallback_to_zero(self):
        rows = [("us", dict(asin="a", currency="USD", price=p))
                for p in (12.50, None, False, 0, float("nan"), 10.49)]
        changes = list(price_changes(rows, "us", "a", "USD"))
        self.assertEqual(changes[1:5], [("missing price", None)]+[("invalid price", None)]*3)
        self.assertEqual(changes[-1], ("observed", Decimal("-2.01")))

    def test_mislabeled_market(self):
        product = dict(asin="a", domain="amazon.ca", currency="USD", price=8)
        row = ("amazon.com", product)
        self.assertEqual(list(price_changes([row], "amazon.com", "a", "USD")),
                         [("different product", None)])

    def test_identity(self):
        rows = [(m, dict(asin=a, currency=c, price=n))
                for m, a, c, n in [("us","a","USD",10), ("us","b","USD",1),
                                    ("uk","a","USD",2), ("us","a","EUR",3),
                                    ("us","a","USD",11)]]
        self.assertEqual(list(price_changes(rows,"us","a","USD")), [
            ("observed",None), ("different product",None), ("different product",None),
            ("check currency",None), ("observed",Decimal("1"))])

    def test_reviewed_and_consistent(self):
        rows = [dict(offer_id=k, pricing=dict(price=dict(currency=c),
                                              price_with_delivery_amount=t))
                for k, c, t in [("a","PLN",7), ("a","PLN",7), ("b","EUR",2),
                                ("c","PLN",None), ("d","PLN",4), ("d","PLN",5),
                                ("e","PLN",3), ("f","PLN",-1)]]
        self.assertEqual(shortlist(rows,set("abcdf")), ([(Decimal(7),"a")],["d"]))

    def test_top_five(self):
        rows = [dict(offer_id=str(i), pricing=dict(price=dict(currency="PLN"),
                                                  price_with_delivery_amount=i))
                for i in range(8,0,-1)]
        self.assertEqual(shortlist(rows,set("12345678"))[0],
                         [(Decimal(i),str(i)) for i in range(1,6)])


if __name__ == "__main__":
    unittest.main()
