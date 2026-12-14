import csv,re,json,sys
rows=list(csv.DictReader(open(sys.argv[1] if len(sys.argv)>1 else 'src/data/jp-food-composition-2023-8th-edition.csv',encoding='utf-8')))
def clean(n):return re.sub(r'[＜＞（）［］]',' ',n).replace('　',' ')
def norm(n):return ' '.join(clean(n).split())
names=[norm(r['食品名']) for r in rows]
FIX={'17042':'調味料類 ドレッシング類 半固体状ドレッシング マヨネーズ 全卵型','17043':'調味料類 ドレッシング類 半固体状ドレッシング マヨネーズ 卵黄型'}
names=[FIX.get(r['食品番号'],n) for r,n in zip(rows,names)]
COLS=[('kcal','エネルギー（kcal）'),('たんぱく質','たんぱく質（g）'),('脂質','脂質（g）'),('炭水化物','炭水化物（g）'),('食物繊維','食物繊維総量（g）'),('食塩相当量','食塩相当量（g）'),
('カルシウム','カルシウム（mg）'),('鉄','鉄（mg）'),('カリウム','カリウム（mg）'),('ビタミンA','レチノール活性当量（µg）'),('ビタミンD','ビタミンD（µg）'),('ビタミンB1','ビタミンB1（mg）'),('ビタミンB2','ビタミンB2（mg）'),('ビタミンC','ビタミンC（mg）'),('コレステロール','コレステロール（mg）')]
def num(v):
    v=v.strip().strip('()')
    if v in('','Tr','-','－'):return 0
    try:return float(v)
    except:return 0
foods=[]
for r,n in zip(rows,names):
    foods.append([r['食品番号'],n]+[num(r[c]) for _,c in COLS])
al=[]
bad=[]
for line in open('aliases.txt',encoding='utf-8'):
    line=line.strip()
    if not line or line.startswith('#'):continue
    p=[x.strip() for x in line.split(';')]
    while len(p)<4:p.append('')
    nm,tok,units,sp=p
    code=None
    if tok.startswith('#'):
        code=tok[1:];i=[r['食品番号'] for r in rows].index(code);print(f'{nm.split("|")[0]:10s} -> {code} {names[i]}  (指定)')
    elif tok:
        t=tok.split()
        c=[(len(n),i) for i,n in enumerate(names) if all(x in n.split() or x in n for x in t)]
        if not c:bad.append((nm,tok));continue
        c.sort();code=rows[c[0][1]]['食品番号']
        print(f'{nm.split("|")[0]:10s} -> {code} {names[c[0][1]]}  ({len(c)}件)')
    u={}
    for kv in units.split(','):
        if '=' in kv:k,v=kv.split('=');u[k.strip()]=float(v)
    al.append({'n':nm.split('|'),'f':code,'u':u,'s':float(sp) if sp else None})
print('NOT FOUND',bad)
json.dump({'cols':[c for c,_ in COLS],'foods':foods,'alias':al},open('out.json','w'),ensure_ascii=False,separators=(',',':'))
