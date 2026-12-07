"""Compare independent coding with the stored reference. Blanks are unreviewed, not zero."""
import argparse
from pathlib import Path
import numpy as np
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser(description=__doc__);p.add_argument('review',type=Path);p.add_argument('--pilot',action='store_true');args=p.parse_args()
private=ROOT/'data/private'; out=ROOT/'outputs/tables'; out.mkdir(exist_ok=True,parents=True)
ref=pd.read_excel(private/('Constructing_You_Pilot_Results.xlsx' if args.pilot else 'Constructing_You_Full_Corpus.xlsx'),sheet_name='Unit annotations' if args.pilot else 'Unit flags'); other=pd.read_excel(args.review,sheet_name='Independent coding')
key=['Blind ID','Unit #' if args.pilot else 'Unit']; metrics=['ID','REL','INT','ACT','SP'] if args.pilot else ['ID','REL','INT','ACT','SP','Constraint level','Assigned desire','Expressed agency','Restricted agency','Violence cue','Coercion cue','Distress cue','Sexual cue level']
assert not ref.duplicated(key).any() and not other.duplicated(key).any(), 'Duplicate unit IDs'
assert set(map(tuple,ref[key].to_numpy()))==set(map(tuple,other[key].to_numpy())), 'Unit IDs differ from reference'
joined=ref[key+metrics].merge(other[key+metrics],on=key,validate='one_to_one',suffixes=('_ref','_review'))
rows=[]
for m in metrics:
    maxval=3 if m in ('Constraint level','Sexual cue level') else 1
    x=pd.to_numeric(joined[m+'_ref'],errors='raise');y=pd.to_numeric(joined[m+'_review'],errors='raise'); mask=x.notna()&y.notna(); x=x[mask].to_numpy();y=y[mask].to_numpy();
    if not (np.isin(x,range(maxval+1)).all() and np.isin(y,range(maxval+1)).all()):raise ValueError(f'Invalid coding in {m}')
    n=len(x); kappa=np.nan; agree=np.nan
    if n:
        agree=float(np.mean(x==y)); mat=np.zeros((maxval+1,maxval+1))
        for a,b in zip(x,y):mat[int(a),int(b)]+=1
        expected=np.outer(mat.sum(axis=1),mat.sum(axis=0))/n
        # Quadratic disagreement weights for ordinal scores, ordinary kappa for binary scores.
        w=(np.arange(maxval+1)[:,None]-np.arange(maxval+1)[None,:])**2/maxval**2
        den=(w*expected).sum();kappa=1-(w*mat).sum()/den if den else np.nan
    rows.append([m,n,len(joined),agree,kappa])
result=pd.DataFrame(rows,columns=['Category','Reviewed units','Total units','Exact agreement','Cohen kappa (quadratic for ordinal)']);result.to_csv(out/('pilot_review_agreement.csv' if args.pilot else 'full_review_agreement.csv'),index=False);print(result.to_string(index=False));print('Agreement with an AI reference is not human-human reliability. Reconcile disagreements before treating review as validated data.')
