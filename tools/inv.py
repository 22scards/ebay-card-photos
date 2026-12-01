import json,csv,re,importlib.util,sys
ids=json.loads(open('ids.json').read())
def load(p):
  src=open(p).read().split('\nbad=')[0].split('\nfor d in D: assert')[0]
  ns={};exec(src,ns);return ns['D']
b2=load('batch2.py');b3=load('batch3.py')
b1rows=list(csv.reader(open('/mnt/user-data/outputs/ebay-upload-psa-scans.csv',encoding='utf-8')))[1:]
b1={r[1]:(r[3],r[19],'Pokemon') for r in b1rows}
order1=[44592338,158908145,167591107,154645732,147459290,61511572,48444666,57970835,129903065,54862898,60250038,54548835,56326415,55065473,167965943,60863775]
rows=[]
for c in order1:
  t,p,k=b1[str(c)];rows.append((str(c),t,p,k,'img%03d'%(3+2*(len(rows)//4))))
for D in (b2,b3):
  for k,c,t,gr,g,kind,y,l,p in D: rows.append((c,t,p,'Pokemon' if kind=='P' else kind,k[:6]))
out=[]
for i,(c,t,p,k,scan) in enumerate(rows,1):
  loc=f"B01-{i:03d}";sku=f"{loc}-{c}"
  grader='BGS' if ' BGS ' in t else 'PSA'
  grade=re.search(r'(?:PSA|BGS) ([\d.]+)',t).group(1)
  out.append(dict(SKU=sku,Box='B01',Slot=i,Cert=c,Grader=grader,Grade=grade,Title=t,Category=k,Price=float(p),eBayItemID=ids[c],Status='Listed',ScanFile=scan))
assert len(out)==76 and len({o['Cert'] for o in out})==76
json.dump(out,open('inventory.json','w'),indent=1)
with open('/mnt/user-data/outputs/inventory.csv','w',newline='',encoding='utf-8') as f:
  w=csv.DictWriter(f,fieldnames=list(out[0]));w.writeheader();w.writerows(out)
print(out[0],out[16],out[-1],sep='\n');print(sum(o['Price'] for o in out))
