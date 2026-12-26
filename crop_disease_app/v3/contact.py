from pathlib import Path
import csv
from PIL import Image,ImageDraw
base=Path('v3/pilot')
rows=list(csv.DictReader((base/'leaves.csv').open(encoding='utf-8')))
for start in range(0,len(rows),50):
    out=Image.new('RGB',(1000,5*155),'white')
    draw=ImageDraw.Draw(out)
    for j,r in enumerate(rows[start:start+50]):
        x=j%10*100
        y=j//10*155
        with Image.open(base/'leaves'/(r['id']+'.jpg')) as im:
            im.thumbnail((99,120))
            out.paste(im,(x,y))
        draw.text((x,y+120),str(start+j)+' '+r['id'][:2]+' '+r['grade'][:1],fill='black')
        draw.text((x,y+135),r['taxon'][:15],fill='black')
    out.save(base/f'contact{start}.jpg',quality=90)
print(len(rows))
