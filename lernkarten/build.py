import json,glob,sys
out=[];ids=set()
for f in sorted(glob.glob('cards/*.json')):
    for c in json.load(open(f,encoding='utf-8')):
        assert c['id'] not in ids,('dup',c['id']); ids.add(c['id'])
        for k in ('id','mod','q','a'): assert c.get(k),(f,c)
        c.setdefault('m','');c.setdefault('e','');c.setdefault('src','')
        out.append(c)
json.dump(out,open('cards.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
print(len(out),'Karten')
