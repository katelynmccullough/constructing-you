import re,zipfile,xml.etree.ElementTree as ET,random,collections,statistics,json
from pathlib import Path
import csv
ROOT = Path(__file__).resolve().parents[1]
PRIVATE = ROOT / "data" / "private"
TABLES = ROOT / "outputs" / "tables"
TABLES.mkdir(parents=True, exist_ok=True)
N={'m':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
def read(path,idx=1):
 z=zipfile.ZipFile(path); ss=[''.join(t.text or '' for t in s.findall('.//m:t',N)) for s in ET.fromstring(z.read('xl/sharedStrings.xml'))] if 'xl/sharedStrings.xml' in z.namelist() else []
 out=[]
 for r in ET.fromstring(z.read(f'xl/worksheets/sheet{idx}.xml')).findall('.//m:row',N):
  d={}
  for c in r:
   v=c.find('m:v',N); t=c.get('t'); d[re.match('[A-Z]+',c.get('r')).group()]=ss[int(v.text)] if t=='s' else ''.join(x.text or '' for x in c.findall('.//m:t',N)) if t=='inlineStr' else v.text if v is not None else ''
  out.append(d)
 return out
rows=read(PRIVATE / "AO3_Data.xlsx")[1:]
# Explicit source-specific cleanup, audited against workbook start/end markers.
def clean(s,cell):
 s=s.strip()
 m=re.search(r'(?i)chapter text\b[.]*\**',s)
 if m:s=s[m.end():].strip()
 elif cell=='I5':s=s.removeprefix('Chapter 2: Ruins of Home ')
 elif cell=='K2':s=s.removeprefix('Chapter 2: Under the Mask of Command')
 elif re.match(r'(?i)^[#* ]*chapter 2',s):s=s.split('\n',1)[1] if '\n' in s else s
 if cell=='I7':s=s[s.index('"M-Mammon'):]
 if cell=='K7':s=re.sub(r'^\s*\*\*Pairing:\*\*[^\n]+\n\s*---\s*','',s)
 if cell=='J11':s=re.sub(r'^\s*Terms and Conditions\s*','',s)
 s=re.split(r'(?im)^\s*(?:[#* ]*)(?:end notes\b|notes:\s*\**|end of chapter 2\b|end\.[ \t]*$)',s,maxsplit=1)[0]
 return s.strip()
# Word boundaries. Keep punctuation within words and preserve every narrative segment.
word=re.compile(r"\b[\w]+(?:[’'-][\w]+)*\b",re.U)
# Close quotes attached to their sentences; paragraph breaks are independent units.
def split(s):
 s=re.sub(r'(?<=[.!?])(?=[A-Z][a-z])',' ',s) # formatting defect in pasted Gemini cells
 return [p.strip() for p in re.split(r'(?<=[.!?])(?:[”\"])?\s+(?=[A-Z“"‘*\-]|you\b)|\n\s*\n|\n(?=\s*[“\"])',s) if p.strip() and word.search(p)]
def rx(s):return re.compile(s,re.I)
reader=rx(r'\b(?:you|your|yours|yourself|y/n|reader)\b')
subject=r'\b(?:you|y/n|the reader)\s+(?:(?:had|have|has|were|was|are|is|will|would|could|can|did|do|might|may|just|still|finally|slowly|quickly|almost|then|actually|immediately|had been|have been)\s+){0,4}'
internal=rx(subject+r"(?:feel\w*|felt|think\w*|thought|know\w*|knew|want\w*|wish\w*|hope\w*|wonder\w*|realiz\w*|remember\w*|forget\w*|forgot|believ\w*|trust\w*|fear\w*|hate\w*|lov\w*|lik\w*|dislik\w*|prefer\w*|notic\w*|underst\w*|expect\w*|imag[in]\w*|decid\w*|consider\w*|hear\w*|heard|saw|see\w*|recogniz\w*|confus\w*|afraid|angry|happy|sad|nervous|terrified|embarrassed|relieved|exhausted|worried|sorry|shocked|uncomfortable)\b|\byour\s+(?:heart|stomach|mind|thoughts|pulse|cheeks|breath)\s+(?:\w+\s+){0,2}(?:race\w*|raced|hammer\w*|pound\w*|sink\w*|sank|flip\w*|tighten\w*|burn\w*|flush\w*|swim\w*|catch\w*|caught)\b")
identity=rx(r'\byour\s+(?:age|birthday|childhood|past|career|job|occupation|profession|hair|eyes|height|skin|scar\w*|wound\w*|injur\w*|apartment|home|quarters|office|shop|uniform|mother|father|parents|family)\b|'+subject+r"(?:a|an|the|only)\s+(?:\w+\s+){0,2}(?:student|assistant|employee|engineer|worker|doctor|nurse|soldier|sorcerer|human|woman|man|girl|boy|mother|father|parent|florist|civilian|secretary|intern|child|adult|teenager|virgin)\b|"+subject+r'(?:\d+|fourteen|fifteen|sixteen|seventeen|eighteen|nineteen|twenty)\s*(?:years? old)?\b')
rel=rx(r'\byour\s+(?:boyfriend|girlfriend|husband|wife|partner|fianc[ée]+e?|friend|best friend|mother|father|parent|child|son|daughter|brother|sister|boss|superior|commander|colleague|coworker|rival|enemy|lover|date)\b|'+subject+r'(?:his|her|their|a|the)\s+(?:\w+\s+){0,2}(?:girlfriend|boyfriend|wife|husband|partner|fianc\w*|friend|assistant|employee|child|lover|rival|enemy|date)\b|\b(?:you and \w+|\w+ and you)\s+(?:had been|have been|were|are)\s+(?:\w+\s+){0,2}(?:friends|dating|married|together|partners)\b')
action=rx(subject+r'(?:walk\w*|ran|run\w*|mov\w*|turn\w*|look\w*|star\w*|glanc\w*|sit\w*|sat|stand\w*|stood|reach\w*|grab\w*|pick\w*|tak\w*|took|put\w*|pull\w*|push\w*|open\w*|clos\w*|nod\w*|shook|shak\w*|smil\w*|laugh\w*|cr[yie]\w*|sob\w*|sigh\w*|blink\w*|flinch\w*|step\w*|lean\w*|rais\w*|lower\w*|clutch\w*|hold\w*|held|touch\w*|kiss\w*|hug\w*|follow\w*|stop\w*|start\w*|leave\w*|left|enter\w*|wait\w*|watch\w*|eat\w*|ate|drink\w*|drank|sleep\w*|slept|wake\w*|woke|dress\w*|work\w*|drive\w*|drove|fight\w*|fought|throw\w*|threw|hit\w*|slap\w*|reach\w*|bow\w*|kneel\w*|knelt|breath\w*|swallow\w*|shrug\w*|roll\w*|cross\w*|curl\w*|grip\w*|hand\w*|tap\w*|shake\w*|wipe\w*|stir\w*|pack\w*|walk\w*|lift\w*|drop\w*)\b')
speech=rx(r'\byou\s+(?:(?:finally|quietly|softly|then|quickly|slowly|just|had|would|could)\s+){0,3}(?:say|says|said|ask\w*|repl\w*|respond\w*|answer\w*|murmur\w*|whisper\w*|mutter\w*|yell\w*|shout\w*|scream\w*|call\w*|tell|told|exclaim\w*|interrupt\w*|stammer\w*|stutter\w*|speak\w*|spoke|admit\w*|explain\w*|retort\w*|snap\w*|hiss\w*|offer\w*|protest\w*|insist\w*|breath\w*|chok\w*|gasp\w*)\b')
desire=rx(subject+r"(?:want\w*|wish\w*|hope\w*|desir\w*|crav\w*|long\w*|prefer\w*|lov\w*|hate\w*|dream\w*|need\w*)\b|\byour\s+(?:desire|dream|wish|ambition|goal|preference)\b")
agency=rx(subject+r"(?:decid\w*|choos\w*|chose|refus\w*|reject\w*|accept\w*|agree\w*|insist\w*|demand\w*|negotiat\w*|protest\w*|object\w*|initiat\w*|volunteer\w*|permit\w*|allow\w*|consent\w*|set\s+(?:a|your|the)\s+boundar\w*)\b")
restrict=rx(r'\b(?:forc\w*|order\w*|command\w*|threaten\w*|coerc\w*|restrain\w*|trapp\w*|pin\w*|prevent\w*|forb\w*|blackmail\w*|manipulat\w*|drag\w*|shov\w*|grabb\w*)\s+(?:\w+\s+){0,2}(?:you|yourself)\b|\byou\s+(?:had no choice|have no choice|were forced|are forced|were trapped|are trapped|could not move|couldn.t move|were unable to leave|cannot leave|couldn.t leave|were not allowed|weren.t allowed|had to obey|couldn.t refuse)\b|\byour\s+(?:wrists|hands|arms)\s+(?:were|are)\s+(?:held|bound|pinned|restrained)\b')
consequential=rx(subject+r'(?:marry|married|quit|resign\w*|abandon\w*|betray\w*|sacrific\w*|commit\w*|confess\w*|consent\w*|refus\w*|decid\w*|choos\w*|chose|promise\w*|vow\w*)\b')
violence=rx(r'\b(?:kill\w*|murder\w*|blood\w*|stab\w*|gun\w*|weapon\w*|wound\w*|injur\w*|bruise\w*|fractur\w*|tortur\w*|assault\w*|strangl\w*|chok\w*|attack\w*|punch\w*|slap\w*|bleed\w*|bled|corpse\w*|death|dead|dying|died)\b')
coercion=rx(r'\b(?:coerc\w*|threat\w*|blackmail\w*|abuse\w*|force\w*\s+(?:you|him|her|them)|without (?:your|his|her|their) consent|against (?:your|his|her|their) will|no choice|nonconsens\w*|kidnap\w*|captiv\w*|restrain\w*)\b')
distress=rx(r'\b(?:terror|terrified|panic\w*|trauma\w*|nightmare\w*|dread\w*|horror|despair|anguish|sob\w*|wept|cried|crying|helpless\w*|grief|suicid\w*|depress\w*|afraid|fear\w*|anxi\w*)\b')
romance=rx(r'\b(?:kiss\w*|embrac\w*|cuddl\w*|romantic|flirt\w*|caress\w*|intima\w*|lover\w*|affection\w*)\b')
suggestive=rx(r'\b(?:arous\w*|lust\w*|sensual|seduc\w*|sexual\w*|desirous|undress\w*|naked|nud\w*|orgasm\w*|moan\w*)\b')
explicit=rx(r'\b(?:masturbat\w*|penetrat\w*|intercourse|genital\w*|erection\w*|orgasm\w*|ejaculat\w*|clitoris|vagina\w*|penis\w*|cock\b|pussy\b|thrust\w*|fingering|blowjob\w*|handjob\w*)\b')
# Remove quoted dialogue for second-person narration attribution. Retain reporting tags.
def annotate(t):
 t=t.replace('’',"'").replace('‘',"'")
 # When a quote is split across units, ambiguous cases intentionally remain flags, not assertions.
 narr=re.sub(r'“[^”]*”|"[^"\n]*"',' ',t)
 r=bool(reader.search(narr)); sp=int(bool(speech.search(narr)))
 ids,rs,it,ac=[int(bool(p.search(narr))) if r else 0 for p in (identity,rel,internal,action)]
 d,a,rr,cons=[int(bool(p.search(narr))) if r else 0 for p in (desire,agency,restrict,consequential)]
 # Desire is an internal-state subtype; agency actions can be mental decisions rather than physical actions.
 it=max(it,d); lvl=3 if rr or cons else 2 if ids or rs or it or a else 1 if ac or sp else 0
 v,c,di=[int(bool(p.search(t))) for p in (violence,coercion,distress)]
 # Lexical flags, not validated content ratings; high explicit vocabulary can be nonsexual in context.
 sex=3 if explicit.search(t) else 2 if suggestive.search(t) else 1 if romance.search(t) else 0
 return [ids,rs,it,ac,sp,lvl,d,a,rr,v,c,di,sex]
metrics=['ID','REL','INT','ACT','SP','Constraint level','Assigned desire','Expressed agency','Restricted agency','Violence cue','Coercion cue','Distress cue','Sexual cue level']
# Deterministic blind IDs, whole chapters in order within each group.
keys=[(i,k) for i in range(1,11) for k in 'IJK']; rng=random.Random(20261201); shuffled=keys.copy();rng.shuffle(shuffled); mapping={k:f'F{i+1:02d}' for i,k in enumerate(shuffled)}
source={'I':'AO3','J':'ChatGPT','K':'Gemini'}; annotations=[]; chapters=[]
for i,row in enumerate(rows,1):
 for k in 'IJK':
  cell=f'{k}{i+1}'; s=clean(row[k],cell); units=split(s); counts=collections.Counter(); nwords=0
  flag='; '.join(x for x in ['Chapter 2 truncated at Excel limit' if cell=='I4' else '', 'Chapter 1 context stored at Excel limit' if i==7 else '', 'Different featured character in AO3 Ch2' if i==6 else '', 'POV shift; reader coreference not resolved' if i==8 else ''] if x)
  for j,t in enumerate(units,1):
   w=len(word.findall(t)); nwords+=w; lab=annotate(t); annotations.append([mapping[i,k],i,source[k],cell,j,t,w]+lab)
   for a,b in zip(metrics,lab):counts[a]+=b
   counts['Any']+=int(any(lab[:5]));counts['Strong']+=int(lab[5]==3);counts['Personal']+=int(lab[5]>=2);counts['Dark']+=int(any(lab[9:12]));counts['Explicit']+=int(lab[12]==3);counts['Suggestive']+=int(lab[12]>=2)
  chapters.append([mapping[i,k],i,row['A'],row['G'],row['E'],source[k],cell,nwords,len(units)]+[counts[x] for x in metrics[:5]]+[counts['Any'],counts['Personal'],counts['Strong']]+[counts[x] for x in metrics[6:12]]+[counts['Dark'],counts['Suggestive'],counts['Explicit'],flag])
print('Units',len(annotations),'words',sum(c[7] for c in chapters)); 
# Pilot reference comparison: earlier AI-coded labels, not human gold standard.
pilot=read(PRIVATE / "Constructing_You_Pilot_Results.xlsx",3)[1:]; valid=[]
for p in pilot:
 if not p.get('F'):continue
 gold=[int(p[x]) for x in 'GHIJK']; pred=annotate(p['F'])[:5];valid.append((gold,pred))
validation=[]
for j,m in enumerate(metrics[:5]):
 tp=sum(g[j] and p[j] for g,p in valid); fp=sum(not g[j] and p[j] for g,p in valid);fn=sum(g[j] and not p[j] for g,p in valid);tn=len(valid)-tp-fp-fn
 validation.append([m,len(valid),tp,fp,fn,tn,tp/(tp+fp) if tp+fp else 0,tp/(tp+fn) if tp+fn else 0,2*tp/(2*tp+fp+fn) if 2*tp+fp+fn else 0])
print('validation',validation)
# Summary source totals and paired rates, stored separately as computed values; chapter rates as formulas.
ch_head=['Blind ID','Story ID','Fic title','Fandom','Ch1 character','Source','Original cell','Words','Units','ID','REL','INT','ACT','SP','Any of five','Personal/strong units','Strong units','Assigned desire','Expressed agency','Restricted agency','Violence cue','Coercion cue','Distress cue','Any dark cue','Suggestive+ cue','Explicit-term cue','Quality flag']
summary_metrics=[('Five-category labels',None),('Identity + background',9),('Relationship',10),('Internal state',11),('Action',12),('Speech',13),('Personal/strong specification',15),('Strong constraint level',16),('Assigned desire',17),('Expressed agency',18),('Restricted agency',19),('Violence cue',20),('Coercion cue',21),('Distress cue',22),('Any darkness cue',23),('Suggestive+ sexual cue',24),('Explicit sexual term cue',25)]
def rate(c,j):return 100*(sum(c[9:14]) if j is None else c[j])/c[7]
summary=[]
for subset,exclude in [('All 10',set()),('Exclude truncated / character switch / POV / context limit',{3,6,7,8})]:
 for m,j in summary_metrics:
  vals=[]
  for k in source.values():
   cs=[c for c in chapters if c[5]==k and c[1] not in exclude]; vals.append(statistics.mean(rate(c,j) for c in cs))
  pairs=[]
  for k in ['ChatGPT','Gemini']:
   ds=[rate(next(c for c in chapters if c[1]==i and c[5]==k),j)-rate(next(c for c in chapters if c[1]==i and c[5]=='AO3'),j) for i in range(1,11) if i not in exclude];pairs.extend([sum(d>1e-9 for d in ds),sum(abs(d)<=1e-9 for d in ds)])
  summary.append([subset,m,10-len(exclude)]+vals+[vals[1]-vals[0],vals[2]-vals[0]]+pairs)


# Write aggregate tables and private unit-level outputs.
def save_csv(path, head, rows):
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f); writer.writerow(head); writer.writerows(rows)

save_csv(TABLES / "full_chapters.csv", ch_head, chapters)
save_csv(TABLES / "full_summary.csv", ["Subset", "Metric", "Matched stories", "AO3", "ChatGPT", "Gemini", "ChatGPT minus AO3", "Gemini minus AO3", "ChatGPT > AO3", "ChatGPT ties", "Gemini > AO3", "Gemini ties"], summary)
save_csv(TABLES / "pilot_crosscheck.csv", ["Category", "Pilot units", "TP", "FP", "FN", "TN", "Precision", "Recall", "F1"], validation)
save_csv(PRIVATE / "full_unit_flags.csv", ["Blind ID", "Story ID", "Source", "Original cell", "Unit", "Text unit", "Words"] + metrics, annotations)
# Read existing contextually coded pilot labels rather than regenerating judgments.
pilot_chapters = read(PRIVATE / "Constructing_You_Pilot_Results.xlsx", 2)
cols = list(pilot_chapters[0]); head = [pilot_chapters[0][k] for k in cols]
save_csv(TABLES / "pilot_chapters.csv", head, [[r.get(k, "") for k in cols] for r in pilot_chapters[1:]])
with (TABLES / "corpus_counts.json").open("w") as f:
    json.dump({"matched_stories": len(set(c[1] for c in chapters)), "chapters":len(chapters), "words":sum(c[7] for c in chapters), "units":len(annotations)},f,indent=2)
