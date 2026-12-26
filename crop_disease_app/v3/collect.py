"""Collect unverified development candidates only. Class numbers follow V2."""
import csv, hashlib, io, json, time
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.parse import urlencode
from concurrent.futures import ThreadPoolExecutor
from PIL import Image

queries = [
'Venturia inaequalis','Diplodia seriata|apple','Gymnosporangium juniperi-virginianae|apple','Malus domestica|leaves',
'Vaccinium corymbosum|leaves','Podosphaera cerasi','Prunus avium|leaves','Cercospora zeae-maydis','Puccinia sorghi','Exserohilum turcicum','Zea mays|leaves',
'Phyllosticta ampelicida','|grape esca','Pseudocercospora vitis','Vitis vinifera|leaves','|citrus greening',
'Xanthomonas arboricola|peach','Prunus persica|leaves','|pepper bacterial spot','Capsicum annuum|bell pepper leaves',
'Alternaria solani|potato','Phytophthora infestans|potato','Solanum tuberosum|leaves','Rubus idaeus|leaves','Glycine max|leaves','Podosphaera xanthii|squash',
'Diplocarpon earlianum','Fragaria × ananassa|leaves','|tomato bacterial spot','Alternaria solani|tomato','Phytophthora infestans|tomato','Passalora fulva','Septoria lycopersici','Tetranychus urticae|tomato','Corynespora cassiicola|tomato','|tomato yellow leaf curl virus','|tomato mosaic virus','Solanum lycopersicum|leaves']
base = Path(__file__).resolve().parent / 'pilot'
labels = json.loads((base.parents[2]/'backend/custom_cnn_v2_class_names.json').read_text())
assert len(queries)==len(labels)==38
def get(url):
    req=Request(url,headers={'User-Agent':'CropLeafStudentPilot/1.0'})
    with urlopen(req,timeout=15) as response:
        return response.read(12000000)
def fetch(item):
    row,url=item
    try:
        data=get(url)
        with Image.open(io.BytesIO(data)) as im:
            if min(im.size)<224 or im.format!='JPEG': return
            im.load()
        key=hashlib.sha256(data).hexdigest()
        return row+[url,key],data
    except Exception as e: print('photo',e,flush=True)

def run():
    folder=base/'candidates'
    folder.mkdir(exist_ok=True,parents=True)
    seen=set()
    with (base/'sources.csv').open('x',encoding='utf-8',newline='') as f, ThreadPoolExecutor(4) as pool:
        w=csv.writer(f)
        w.writerow('id candidate taxon grade observation photographer license attribution image sha256'.split())
        for i,query in enumerate(queries):
            name,_,q=query.partition('|')
            params=dict(photo_license='cc-by,cc0',per_page=100,photos='true',order_by='votes')
            if name: params['taxon_name']=name
            if q: params['q']=q
            time.sleep(1.1)
            try:
                results=json.loads(get('https://api.inaturalist.org/v1/observations?'+urlencode(params)))['results']
            except Exception as e:
                print(i,e,flush=True)
                continue
            choices=[]
            for r in results:
                p=next((p for p in r['photos'] if p['license_code'] in ('cc-by','cc0') and p['url'].endswith('/square.jpg') and not p.get('hidden')),None)
                if not p or not p['url'].startswith('https://inaturalist-open-data.s3.amazonaws.com/'): continue
                row=[str(i).zfill(2)+'_'+str(p['id']),labels[i],(r.get('taxon') or {}).get('name'),r['quality_grade'],r['uri'],r['user']['login'],p['license_code'],p['attribution']]
                choices.append((row,p['url'].replace('/square.jpg','/medium.jpg')))
            n=0
            for result in pool.map(fetch,choices[:12]):
                if not result: continue
                row,data=result
                if row[-1] in seen: continue
                seen.add(row[-1])
                (folder/(row[0]+'.jpg')).write_bytes(data)
                w.writerow(row)
                n+=1
                if n==10: break
            f.flush()
            print(i,query,len(results),n,flush=True)
if __name__=='__main__': run()
