"""Regenerate figures from recorded evidence without retraining."""
from pathlib import Path
import json
import os
os.environ.setdefault('MPLCONFIGDIR','/tmp/portfolio-mpl')
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'axes.spines.top':False,'axes.spines.right':False,'axes.prop_cycle':plt.cycler(color=['#0F766E','#111827','#0F766E99']),'figure.facecolor':'#F8FAFC','axes.facecolor':'#F8FAFC','font.size':11})
def save(root,fig):
 for ext in ('png','svg'):fig.savefig(root/f'docs/assets/evaluation.{ext}',dpi=150,bbox_inches='tight')

from matplotlib.colors import LinearSegmentedColormap
root=Path(__file__).resolve().parent;r=json.loads((root/'docs/evaluation.json').read_text());fig,axes=plt.subplots(1,2,figsize=(11,4.4),layout='constrained');points=r['month_end_normalized_growth'];tickers=list(r['statistics'])
from datetime import date
for t,c,style in zip(tickers,['#111827','#0F766E','#111827','#0F766E'],['-','-','--','--']):axes[0].plot([date.fromisoformat(r['window']['start'])]+[date.fromisoformat(p['date']) for p in points],[1]+[p['values'][t] for p in points],label=t,color=c,linestyle=style)
axes[0].set(title='Month-end normalized adjusted-price growth',ylabel='First observed close = 1');axes[0].legend(frameon=False,fontsize=9);axes[0].tick_params(axis='x',rotation=25)
matrix=[[r['return_correlation'][a][b] for b in tickers] for a in tickers];image=axes[1].imshow(matrix,cmap=LinearSegmentedColormap.from_list('lab',['#F8FAFC','#0F766E']),vmin=-1,vmax=1);axes[1].set_xticks(range(4),tickers);axes[1].set_yticks(range(4),tickers);axes[1].set_title('Observed daily return correlation')
for i in range(4):
 for j in range(4):axes[1].text(j,i,f'{matrix[i][j]:.2f}',ha='center',va='center',color='#F8FAFC' if matrix[i][j]>.5 else '#111827')
fig.colorbar(image,ax=axes[1],fraction=.046,pad=.04);save(root,fig)
