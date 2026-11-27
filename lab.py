import json
from datetime import date
from analysis import ROOT,TICKERS,load,summarize

def schema():
 r=json.loads((ROOT/'docs/evaluation.json').read_text());return dict(title='Tech Stock Lab',description='Historical adjusted-price returns, volatility, drawdown and tail-risk comparisons.',notice=f"Cached snapshot: {r['window']['start']} through {r['window']['end']}. Not live quotes or forecasts. All returned rates are fractions (0.01 = 1%).",fields=[dict(name='ticker',label='Stock',type='select',options=list(TICKERS)),dict(name='start',label='Start date',type='date',default=r['window']['start']),dict(name='end',label='End date',type='date',default=r['window']['end'])])
def action(payload):
 if set(payload)!={'ticker','start','end'} or payload['ticker'] not in TICKERS:raise ValueError('Choose one of the fixed four tickers and a date range')
 start=date.fromisoformat(payload['start']);end=date.fromisoformat(payload['end'])
 if start>end:raise ValueError('Start must precede end')
 try:prices,_=load()
 except FileNotFoundError:raise ValueError('Fetch cached snapshots first: python fetch.py') from None
 selected=prices.loc[str(start):str(end),payload['ticker']]
 if len(selected)<21:raise ValueError('Choose a range with at least 21 common trading observations')
 return dict(ticker=payload['ticker'],observed_start=selected.index[0].date().isoformat(),observed_end=selected.index[-1].date().isoformat(),statistics=summarize(selected),limitation='Historical sample estimates; no prediction, trading recommendation or future loss bound. Adjusted-close returns already include provider distribution adjustments.')
