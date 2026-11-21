"""Draft generator for data/word_parts.csv (needs: pip install german-nouns wordfreq).
# Draft generator for data/word_parts.csv (not used by the build). Needs: pip install german-nouns wordfreq.
# Its output must be reviewed by hand: automatic splits are often wrong (Verbrauch is not Verb + Rauch).
Every result must be reviewed by hand before it goes into the CSV.
Run from the repo root: python3 build/tools/word_parts_draft.py"""
import sys,re,csv,json; sys.path.insert(0,'build'); import build as B
from wordfreq import zipf_frequency as Z
LEXG={}
with open(__import__('os').path.join(__import__('os').path.dirname(__import__('german_nouns').__path__[0] if hasattr(__import__('german_nouns'),'__path__') else ''),'german_nouns','nouns.csv') if False else '/usr/local/lib/python3.13/dist-packages/german_nouns/nouns.csv',encoding='utf-8') as f:
    for r in csv.DictReader(f):
        l=r['lemma']; gs={r[k] for k in ('genus','genus 1','genus 2','genus 3') if r.get(k) in ('m','f','n')}
        if l and gs and l[0].isupper() and 'Substantiv' in r['pos'] and not any(x in r['pos'] for x in ('Eigenname','Toponym','Vorname','Nachname','Abkürzung')):
            LEXG.setdefault(l.lower(),[l,set()])[1].update(gs)
ART={'m':'der','f':'die','n':'das'}; G={'der':'m','die':'f','das':'n'}
FIX={'tag':'der','bus':'der','foto':'das','fund':'der','gummi':'der','luft':'die','mensch':'der','mode':'die','plastik':'das','radar':'das','service':'der','viertel':'das','virus':'das','wetter':'das','alter':'das','gehalt':'das','steuer':'die','teil':'der','leiter':'der','bund':'der','see':'der','band':'das','erbe':'das','tor':'das','kunde':'der','kiefer':'der'}
PL={'kosten':'die Kosten','daten':'die Daten','eltern':'die Eltern','leute':'die Leute','ferien':'die Ferien','lebensmittel':'die Lebensmittel'}
PART={'aus','ein','an','auf','ab','vor','nach','bei','mit','zu','um','über','unter','durch','gegen','hinter','zwischen','für','ent','ver','be','ge','er','zer','miss','ur','un','wider','weg','her','hin','zurück','fort','dar','los','voll','wieder','zusammen','ober','neben','inter','haupt','gesamt','eigen','selbst','fremd','sonder','mehr','viel','klein','groß','hoch','neu','alt','aber','all','dis','re','de','ex','sie','tab','met','abt','dia','fehl','ken','real','rest','elektro','fix','rund','schied'}
books={b:B.read_words(b) for b in B.BOOKS}
OUR={}; EN={}; VERB={}
for b,R in books.items():
    for d in R:
        g=re.sub(r'\s*\(.*?\)','',d['g'].replace('​','')).strip()
        m=re.fullmatch(r'(der|die|das) ([A-ZÄÖÜ][a-zäöüß]+)',g)
        if m and not d.get('pt'):
            OUR.setdefault(m.group(2).lower(),(m.group(1),m.group(2))); EN.setdefault(m.group(2).lower(),d['en'])
        if d.get('pt') and re.fullmatch(r'[a-zäöüß]+',g): VERB.setdefault(g,d['en'])
def noun(w):
    if w in PL: return PL[w], EN.get(w,'')
    if w in OUR: return OUR[w][0]+' '+OUR[w][1], EN.get(w,'')
    if w in LEXG and (Z(w,'de')>=3.0 or (len(w)>=7 and Z(w,'de')>=2.3)) and len(w)>=3:
        l,gs=LEXG[w]
        a=FIX.get(w) or (ART[next(iter(gs))] if len(gs)==1 else None)
        return ((a+' ') if a else '')+l, EN.get(w,'')
    return None
def first(pre):
    """Best reading of the first part: the noun or verb that is most common, preferring words from our books,
    and penalising each letter that has to be removed (linking s / n / en ...)."""
    if pre in PART: return None
    if pre in PL: return PL[pre], EN.get(pre,'')
    if pre.endswith('e') and pre+'n' in VERB:  # Wartezeit, Ladekabel, Lesezugriff, Badewanne
        return pre+'n', VERB.get(pre+'n','')
    best=None
    def offer(score, res):
        nonlocal best
        if res and (best is None or score > best[0]): best = (score, res)
    for k,f in [(0,'')]+[(len(x),x) for x in ('s','n','es','en','e','er','ens')]:
        if f and not pre.endswith(f): continue
        c = pre[:-len(f)] if f else pre
        if len(c) < 3 or c in PART: continue
        r = noun(c)
        if r: offer(Z(c,'de') - 0.6*k + (2 if c in OUR else 0), r)
    if pre+'e' not in PART:
        r = noun(pre+'e')
        if r: offer(Z(pre+'e','de') - 0.6 + (2 if pre+'e' in OUR else 0), r)
    for inf in (pre+'en', pre+'n'):
        if inf in VERB or (inf in LEXG and 'n' in LEXG[inf][1] and Z(inf,'de')>=3.5):
            offer(Z(inf,'de') - 1.2 + (1 if inf in VERB else 0), (inf, VERB.get(inf,'')))
    return best[1] if best else None
def head(suf, art):
    if suf in OUR: return (OUR[suf][0]+' '+OUR[suf][1], EN.get(suf,'')) if OUR[suf][0]==art else None
    if suf in LEXG and Z(suf,'de')>=3.0 and G[art] in LEXG[suf][1]:
        return art+' '+LEXG[suf][0], EN.get(suf,'')
    return None
def split(word,art):
    w=word.lower()
    for i in range(3,len(w)-2):
        suf=w[i:]
        if len(suf)<3: continue
        h=head(suf,art)
        if not h: continue
        p=first(w[:i])
        if p: return p,h
    return None
res={}
for b,R in books.items():
    for d in R:
        g=re.sub(r'\s*\(.*?\)','',d['g'].replace('​','')).strip()
        m=re.fullmatch(r'(der|die|das) ([A-ZÄÖÜ][a-zäöüß]+)',g)
        if not m or d.get('pt'): continue
        s=split(m.group(2),m.group(1))
        if s: res[m.group(2)]=[s[0][0],s[0][1],s[1][0],s[1][1]]
json.dump(res,open('word_parts_draft.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
print(len(res))
