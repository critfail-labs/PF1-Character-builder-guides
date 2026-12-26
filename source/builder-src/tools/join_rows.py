"""Puts the class builds' rows into a 53-workshop-data.js: a row with the same name is replaced, the others are added at the end.
python3 join_rows.py <53-workshop-data.js> <class-rows.json> <out.js>"""
import json,re,sys
base,rows,out=sys.argv[1:]; t=open(base).read(); i=t.rindex('];'); rows=json.load(open(rows))
name=lambda r:(lambda m:m and (m[1] or m[2]).replace("\\'","'"))(re.match(r"  \{ ?n: (?:'((?:[^'\\]|\\.)*)'|\"([^\"]*)\")",r))
parts=re.split(r'(?m)^(?=  \{ ?n: |  //)',t[:i]); done=set()
for k,r in enumerate(parts):
    n=name(r)
    if n in rows: parts[k]=rows[n]+'\n'; done.add(n)
body=''.join(parts).rstrip().rstrip(','); open(out,'w').write(body+',\n'+''.join(r+'\n' for n,r in rows.items() if n not in done)+t[i:])
print('replaced',len(done),'added',len(rows)-len(done))
