"""Historical adjusted-price statistics, without predictions or missing-data fill."""
from pathlib import Path
import math
import numpy as np,pandas as pd
ROOT=Path(__file__).resolve().parent
TICKERS=('AAPL','MSFT','AMZN','GOOGL')
def read_stock(path):
 frame=pd.read_csv(path)
 if list(frame.columns)!=['Date','Adj Close','Close','High','Low','Open','Volume']:raise ValueError('Unexpected cached stock schema')
 dates=pd.to_datetime(frame.pop('Date'),errors='raise',utc=True).dt.tz_convert(None)
 if dates.duplicated().any() or not dates.is_monotonic_increasing:raise ValueError('Dates must be unique and ordered')
 values=frame.to_numpy(float)
 if not np.isfinite(values).all() or (frame[['Adj Close','Close','High','Low','Open']]<=0).any().any() or (frame.Volume<0).any():raise ValueError('Invalid prices/volume; missing values are never filled')
 if (frame.High+1e-8<frame[['Open','Close','Low']].max(axis=1)).any() or (frame.Low-1e-8>frame[['Open','Close','High']].min(axis=1)).any():raise ValueError('Inconsistent OHLC bars')
 frame.index=pd.DatetimeIndex(dates);return frame

def load():
 frames={t:read_stock(ROOT/f'runtime/data/{t}.csv') for t in TICKERS};aligned=pd.concat({t:f['Adj Close'] for t,f in frames.items()},axis=1,join='inner')
 if len(aligned)<21:raise ValueError('Insufficient common observations')
 return aligned,dict(original_rows={t:len(f) for t,f in frames.items()},aligned_rows=len(aligned),removed_dates={t:len(f)-len(aligned) for t,f in frames.items()},fill_policy='none; exact common-date intersection')

def tail_risk(returns,confidence=.95):
 r=np.asarray(returns,float)
 if r.ndim!=1 or len(r)<2 or not np.isfinite(r).all() or (r<=-1).any() or not .5<confidence<1:raise ValueError('Invalid return sample or confidence')
 losses=np.sort(-r);var=float(losses[min(len(r)-1,math.ceil(confidence*len(r))-1)]);mass=len(r)*(1-confidence);weights=np.clip(mass-np.arange(len(r)),0,1);es=float(losses[::-1]@weights/mass)
 return dict(confidence=confidence,historical_VaR=var,historical_ES=es,effective_tail_observations=mass,convention='signed loss=-return; inverse empirical CDF VaR; ES integrates fractional worst-tail mass')

def summarize(prices):
 p=np.asarray(prices,float)
 if p.ndim!=1 or len(p)<3 or not np.isfinite(p).all() or (p<=0).any():raise ValueError('Expected finite positive prices')
 r=p[1:]/p[:-1]-1;growth=p/p[0];drawdown=growth/np.maximum.accumulate(growth)-1
 return dict(price_observations=len(p),return_observations=len(r),total_adjusted_return=float(growth[-1]-1),annualized_geometric_return=float(np.expm1(np.log1p(r).mean()*252)),annualized_volatility=float(r.std(ddof=1)*np.sqrt(252)),maximum_drawdown=float(-drawdown.min()),**tail_risk(r))
