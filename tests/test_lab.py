import math,tempfile,unittest
from pathlib import Path
import numpy as np,pandas as pd
from analysis import summarize,tail_risk,read_stock
class Tests(unittest.TestCase):
 def test_return_volatility_and_drawdown_reference(self):
  p=np.array([100,120,90,110.]);m=summarize(p);r=np.array([.2,-.25,110/90-1]);self.assertAlmostEqual(m['total_adjusted_return'],.1);self.assertAlmostEqual(m['maximum_drawdown'],.25);self.assertAlmostEqual(m['annualized_volatility'],r.std(ddof=1)*math.sqrt(252));self.assertAlmostEqual(m['annualized_geometric_return'],(1.1)**84-1,places=7)
 def test_fractional_expected_shortfall_hand_reference(self):
  r=np.array([-.01,-.02,-.03,-.04]);m=tail_risk(r,.625);self.assertAlmostEqual(m['historical_VaR'],.03);self.assertAlmostEqual(m['historical_ES'],(.04+.5*.03)/1.5)
 def test_data_validation(self):
  with tempfile.TemporaryDirectory() as folder:
   p=Path(folder)/'prices.csv';base='Date,Adj Close,Close,High,Low,Open,Volume\n2020-01-01,100,100,110,90,100,20\n2020-01-02,101,101,110,90,100,30\n';p.write_text(base);self.assertEqual(len(read_stock(p)),2)
   for bad in (base.replace('101,101','nan,101'),base.replace('2020-01-02','2020-01-01'),base.replace('110,90','80,90')):
    p.write_text(bad)
    with self.assertRaises(ValueError):read_stock(p)
 def test_risk_and_price_failures(self):
  for p in ([100,0,120],[100,float('nan'),120]):
   with self.assertRaises(ValueError):summarize(p)
  with self.assertRaises(ValueError):tail_risk([-.01,-1])
