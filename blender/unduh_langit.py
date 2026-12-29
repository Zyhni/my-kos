import json,urllib.request,os,sys
from concurrent.futures import ThreadPoolExecutor
def get(u):
    for i in range(4):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'website-builder/1.0'}),timeout=180).read()
        except Exception as e: err=e
    raise err
def save(u,p):
    os.makedirs(os.path.dirname(p),exist_ok=True)
    if not os.path.exists(p): b=get(u);open(p,'wb').write(b)
def m(n):
    try:
        d=json.loads(get('https://api.polyhaven.com/files/'+n))['gltf'];d=d['1k']['gltf']
        save(d['url'],f'assets/m/{n}/{n}.gltf')
        for k,v in d['include'].items(): save(v['url'],f'assets/m/{n}/{k}')
    except Exception as e: print('X',n,repr(e))
def t(n):
    try:
        d=json.loads(get('https://api.polyhaven.com/files/'+n))
        for k in('Diffuse','Rough','nor_gl','AO','Displacement'):
            if k in d and k!='AO': save(d[k]['2k' if k!='Displacement' else '1k']['jpg']['url'],f'assets/t2/{n}_{k}.jpg')
    except Exception as e: print('X',n,repr(e))
def h(a):
    n,r=a;d=json.loads(get('https://api.polyhaven.com/files/'+n))['hdri'][r]['hdr'];save(d['url'],f'assets/h/{n}.hdr')

H=[(n,'4k') for n in 'salt_rock_beach_dusk noordhoek_sunset ingwe_beach_dusk rosendal_park_sunset modern_evening_street urban_street_04 old_tree_in_city_park durban_pier_dawn'.split()]
with ThreadPoolExecutor(8) as p: list(p.map(h,H))
