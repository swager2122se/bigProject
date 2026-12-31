import unittest
import numpy as np
import pandas as pd
from audit import split_for, stream_indices


class CalendarTests(unittest.TestCase):
    def setUp(self):
        self.d = pd.DataFrame({
            "recid": np.arange(120), "year": 1988, "month": np.tile(np.arange(1,13),10),
            "site": np.repeat(["A","B","C"],40), "split": "train",
            "score": np.arange(120)**2, "D": np.arange(120)%2
        })

    def test_permutations(self):
        slots, orders = stream_indices(self.d, 49)
        self.assertTrue(np.array_equal(slots, np.sort(self.d.month)))
        for name,idx in orders.items():
            replay = self.d.iloc[idx]
            self.assertEqual(dict(zip(replay.recid,replay.score)),dict(zip(self.d.recid,self.d.score)))
            if name != "pooled":
                pd.testing.assert_frame_equal(pd.crosstab(replay.site,slots),
                                              pd.crosstab(self.d.site,self.d.month),check_names=False)
        self.assertFalse(np.array_equal(orders["original"],orders["within_site"]))
        # Changing the reward or assignment cannot change any order.
        _, again = stream_indices(self.d.assign(score=-50,D=0),49)
        for name in orders:
            np.testing.assert_array_equal(orders[name],again[name])

    def test_separation(self):
        for key,val in [("year",1989),("split","test"),("recid",1)]:
            d = self.d.copy()
            d.loc[0,key] = val
            with self.assertRaises(ValueError):
                stream_indices(d, 1)
        self.assertEqual(set(map(split_for, range(120))), {"train","test","validation"})


if __name__ == "__main__":
    unittest.main()
