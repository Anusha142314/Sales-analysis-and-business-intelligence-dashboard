import unittest
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from analysis import load_sales_data, calculate_kpis, sales_by_dimension, monthly_trend

DATA=Path(__file__).resolve().parents[1]/"data"/"sales_data.csv"
class SalesAnalysisTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.df=load_sales_data(DATA)
    def test_1800_rows(self): self.assertEqual(len(self.df),1800)
    def test_unique_orders(self): self.assertEqual(self.df.Order_ID.nunique(),len(self.df))
    def test_positive_sales_profit(self): self.assertTrue((self.df.Sales>0).all()); self.assertTrue((self.df.Profit>0).all())
    def test_kpis_match_dataframe(self):
        k=calculate_kpis(self.df); self.assertAlmostEqual(k["total_sales"],self.df.Sales.sum()); self.assertAlmostEqual(k["total_profit"],self.df.Profit.sum()); self.assertEqual(k["orders"],self.df.Order_ID.nunique())
    def test_regions_grouped(self): self.assertEqual(set(sales_by_dimension(self.df,"Region").Region),set(self.df.Region))
    def test_months_sorted(self): self.assertTrue(monthly_trend(self.df).Month.is_monotonic_increasing)
if __name__=="__main__": unittest.main()
