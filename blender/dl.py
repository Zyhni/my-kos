import json,urllib.request,os
from concurrent.futures import ThreadPoolExecutor
def get(u):
    for i in range(4):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'website-builder/1.0'}),timeout=120).read()
        except Exception as e: err=e
    raise err
def save(u,p):
    os.makedirs(os.path.dirname(p),exist_ok=True)
    if not os.path.exists(p): open(p,'wb').write(get(u))
M='plastic_monobloc_chair_01 desk_lamp_arm_01 exterior_aircon_unit small_lpg_tank Ukulele_01 plastic_broom street_lamp_01 throw_pillows_01 wall_clock book_encyclopedia_set_01 concrete_cat_statue rubber_duck_toy power_box_01 gamepad potted_plant_01 potted_plant_02 potted_plant_04 calathea_orbifolia_01 pachira_aquatica_01 anthurium_botany_01 electric_stove vintage_electric_kettle boombox planter_box_01 shrub_03 shrub_04 fern_02 ceiling_fan steel_frame_shelves_01 round_wooden_table_01 metal_stool_02 wicker_basket_01 jacaranda_tree modular_electricity_poles hanging_picture_frame_01 standing_picture_frame_01 folding_wooden_stool watering_can_metal_01 television_02 football vintage_suitcase garden_hose_wall_mounted_01 brass_pan_01 pot_enamel_01 wooden_bowl_02 plastic_crate_02 modern_arm_chair_01 cardboard_box_01 wooden_ladder_02'.split()
T='clay_roof_tiles_02 white_stucco terrazzo_tiles laminate_floor_02 concrete_pavers asphalt_02 grass_ground waffle_pique_cotton cotton_jersey plywood square_tiled_wall painted_concrete concrete_floor_02 fabric_pattern_05 quatrefoil_jacquard_fabric corrugated_iron wood_floor'.split()
def m(n):
    try:
        d=json.loads(get('https://api.polyhaven.com/files/'+n))['gltf'];d=d.get('1k' if n not in('Ukulele_01','potted_plant_01','desk_lamp_arm_01','throw_pillows_01') else '2k')['gltf']
        save(d['url'],f'assets/m/{n}/{n}.gltf')
        for k,v in d['include'].items(): save(v['url'],f'assets/m/{n}/{k}')
    except Exception as e: print('X',n,repr(e))
def t(n):
    try:
        d=json.loads(get('https://api.polyhaven.com/files/'+n))
        for k in('Diffuse','Rough','nor_gl'):
            if k in d: save(d[k]['2k' if n in('laminate_floor_02','clay_roof_tiles_02') else '1k']['jpg']['url'],f'assets/t/{n}_{k}.jpg')
            else: print('no',n,k)
    except Exception as e: print('X',n,repr(e))
def h(n):
    d=json.loads(get('https://api.polyhaven.com/files/'+n))['hdri']['1k']['hdr'];save(d['url'],f'assets/{n}.hdr')
with ThreadPoolExecutor(8) as p: list(p.map(m,M));list(p.map(t,T));list(p.map(h,['studio_small_08','kloofendal_48d_partly_cloudy_puresky','qwantani_dusk_2_puresky']))
