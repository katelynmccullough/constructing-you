"""Generate slide-ready PNG and editable SVG charts from reproducible tables."""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[1]
T=ROOT/'outputs/tables'; F=ROOT/'outputs/figures'; F.mkdir(exist_ok=True)
SOURCES=['AO3','ChatGPT','Gemini']; COLORS=['#822f50','#62476e','#327781']
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':13,'axes.spines.top':False,'axes.spines.right':False,'axes.labelcolor':'#3d3039','text.color':'#292127','xtick.color':'#453740','ytick.color':'#453740','figure.facecolor':'#faf7f2','axes.facecolor':'#faf7f2','savefig.facecolor':'#faf7f2','svg.fonttype':'none'})
full=pd.read_csv(T/'full_summary.csv'); a=full[full['Subset']=='All 10'].set_index('Metric'); b=full[full['Matched stories']==6].set_index('Metric')
pilot=pd.read_csv(T/'pilot_chapters.csv'); ch=pd.read_csv(T/'full_chapters.csv'); val=pd.read_csv(T/'pilot_crosscheck.csv')
CATS=['ID','REL','INT','ACT','SP']; names=['Identity','Relationship','Internal state','Action','Speech']
ps=pilot.groupby('Source')[CATS+['Words']].sum().reindex(SOURCES); pr=ps[CATS].div(ps.Words,axis=0)*100
# Verify matched sets and original results before creating figures.
assert len(ch)==30 and ch['Words'].sum()==73217 and ch['Units'].sum()==8607
assert len(pilot)==30 and pilot.Words.sum()==4500 and pilot.Units.sum()==362
assert ps[CATS].sum(axis=1).tolist()==[88,91,56]
assert ch.groupby('Story ID').Source.nunique().eq(3).all()
pr.to_csv(T/'pilot_category_rates.csv'); ps.to_csv(T/'pilot_source_counts.csv')

def setup(title, subtitle, ylabel, figsize=(12,6.75)):
    fig,ax=plt.subplots(figsize=figsize); fig.subplots_adjust(left=.11,right=.96,top=.78,bottom=.21)
    fig.text(.11,.94,title,fontsize=20,fontweight='bold',va='top');fig.text(.11,.865,subtitle,fontsize=12,color='#655760',va='top')
    ax.set_ylabel(ylabel);ax.set_axisbelow(True);ax.yaxis.grid(True,alpha=.18);ax.spines['left'].set_alpha(.35);ax.spines['bottom'].set_alpha(.35)
    return fig,ax

def save(fig,name,note):
    fig.text(.11,.065,note,fontsize=9,color='#655760',va='bottom',wrap=True)
    for ext in ('png','svg'):fig.savefig(F/f'{name}.{ext}',dpi=220)
    plt.close(fig)

def grouped(ax, arr, labels, digits=2):
    x=np.arange(len(labels)); width=.24
    for i,(s,c) in enumerate(zip(SOURCES,COLORS)):
        bars=ax.bar(x+(i-1)*width,arr[i],width,label=s,color=c)
        ax.bar_label(bars,fmt=f'%.{digits}f',fontsize=10,padding=3)
    ax.set_xticks(x,labels);ax.set_ylim(0,max(np.max(arr)*1.28,.05));ax.legend(frameon=False,ncol=3,loc='upper right',fontsize=11)

def sourcebars(ax, vals):
    bars=ax.bar(SOURCES,vals,color=COLORS,width=.52);ax.bar_label(bars,fmt='%.2f',padding=5,fontweight='bold');ax.set_ylim(0,max(vals)*1.25)

fig,ax=setup('Reader construction differs by model','Contextual pilot • 150 words × 10 matched stories per source','Category labels / 100 words');sourcebars(ax,pr.sum(axis=1).values);save(fig,'01_pilot_density','AI-assisted contextual coding; not independently human-validated. Multiple labels per text unit are allowed.')
fig,ax=setup('Different sources specify different parts of “you”','Contextual pilot • five categories, equal-length excerpts','Category labels / 100 words');grouped(ax,pr.values,names,2);save(fig,'02_pilot_categories','Pilot result, not a population estimate. ChatGPT has the highest internal-state rate; AO3 has the highest relationship rate.')
fig,ax=setup('The full-text screen detects more actions in ChatGPT','Automated lexical screen • chapter-normalized means, 10 matched stories','Detected labels / 100 words');metrics=['Identity + background','Relationship','Internal state','Action','Speech'];grouped(ax,a.loc[metrics,SOURCES].T.values,names,2);save(fig,'03_full_categories','Exploratory pattern flags only. Low recall means these are not reliable estimates of true category prevalence.')
fig,ax=setup('Violence cues rise; explicit sexual cues fall','Full-text lexical screen • mean chapter rates, 10 matched stories','Flagged units / 100 words');grouped(ax,a.loc[['Violence cue','Explicit sexual term cue'],SOURCES].T.values,['Violence-related cues','Explicit sexual-term cues'],3);save(fig,'04_content_transformation','Lexical vocabulary, not a validated darkness or explicitness rating. Differences may reflect plot, genre or model behavior.')
fig,ax=setup('More participation does not establish less autonomy','Full-text lexical screen • separate indicators, 10 matched stories','Flagged units / 100 words');grouped(ax,a.loc[['Personal/strong specification','Strong constraint level','Restricted agency'],SOURCES].T.values,['Personal / strong\nspecification','Strong constraint\ncue','Restricted agency\ncue'],3);save(fig,'05_agency_indicators','Exploratory proxy measures. Do not combine into a single autonomy score or interpret as actual loss of agency.')
fig,ax=setup('The screen misses most contextual annotations','Cross-check against 362 AI-assisted pilot units • not a human gold standard','Share of reference-positive units detected');bars=ax.bar(names,val.Recall,color='#822f50',width=.6);ax.bar_label(bars,labels=[f'{v:.0%}' for v in val.Recall],padding=4);ax.set_ylim(0,1);from matplotlib.ticker import PercentFormatter;ax.yaxis.set_major_formatter(PercentFormatter(1));save(fig,'06_classifier_recall','Reference labels are themselves unvalidated. Recall is low across all five categories; semantic claims need independent coding.')
fig,ax=setup('Violence-cue pattern survives quality exclusions','Matched differences from AO3 • full sample (10) and restricted sample (6)','Difference in flagged units / 100 words');metrics=['Violence cue','Explicit sexual term cue'];x=np.arange(2);w=.18
for i,(model,col) in enumerate(zip(SOURCES[1:],COLORS[1:])):
    for j,(table,subset) in enumerate([(a,'all 10'),(b,'restricted 6')]):
        vals=(table.loc[metrics,model]-table.loc[metrics,'AO3']).values;bars=ax.bar(x+(i*2+j-1.5)*w,vals,w,color=col,alpha=1 if j==0 else .46,label=f'{model} · {subset}');ax.bar_label(bars,fmt='%.3f',fontsize=10,padding=3)
ax.axhline(0,color='#453740',lw=.8);ax.set_xticks(x,['Violence-related cues','Explicit sexual-term cues']);ax.set_ylim(-.19,.24);ax.legend(frameon=False,ncol=2,fontsize=10,loc='upper right');save(fig,'07_sensitivity','Restricted sample excludes truncation, chapter-character mismatch, truncated context and POV shift (stories 3, 6, 7, 8).')
# Show individual paired results to avoid hiding variation in means.
fig,ax=setup('Violence cues rise in 8 of 10 pairs per model','Each point is a story-level difference from its original AO3 chapter','Difference in flagged units / 100 words');wide=ch.assign(rate=100*ch['Violence cue']/ch.Words).pivot(index='Story ID',columns='Source',values='rate');
for i,(m,c) in enumerate(zip(SOURCES[1:],COLORS[1:])):ax.scatter(np.arange(1,11)+(i-.5)*.19,wide[m]-wide['AO3'],label=m,color=c,s=65)
ax.axhline(0,color='#453740',lw=1);ax.set_xticks(range(1,11));ax.set_xlabel('Matched story ID');ax.legend(frameon=False);save(fig,'08_paired_violence','Each story has equal weight in the aggregate. A positive difference indicates more detected violence vocabulary, not necessarily darker tone.')
print(f'Exported {len(list(F.glob("*.png")))} figures in PNG and SVG.')
