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
M='sofa_02 sofa_03 Sofa_01 modern_wooden_cabinet drawer_cabinet wooden_bookshelf_worn wooden_display_shelves_01 painted_wooden_shelves metal_office_desk WoodenTable_01 WoodenTable_03 wooden_table_02 small_wooden_table_01 dining_table dining_chair_02 SchoolChair_01 GreenChair_01 mid_century_lounge_chair classic_laptop hanging_industrial_lamp modern_ceiling_lamp_01 caged_hanging_light industrial_wall_lamp industrial_wall_sconce decorative_book_set_01 stationery_supplies vintage_day_bed old_bed_frame painted_wooden_nightstand side_table_01 side_table_tall_01 coffee_table_round_01 modern_coffee_table_01 covered_car tree_small_02 island_tree_01 island_tree_02 modular_electric_cables street_lamp_02 metal_trash_can large_iron_gate searsia_lucida searsia_burchellii planter_pot_clay planter_box_02 gallinera_chair standing_picture_frame_02 hanging_picture_frame_02 utility_box_01 utility_box_02 tea_set_01 ceramic_vase_01 grass_medium_01 grass_bermuda_01 weed_plant_02 wooden_stool_01 trashbag wicker_basket_02 painted_wooden_chair_01 wooden_broom rubber_boots alarm_clock_01 shrub_01 shrub_02'.split()
T='painted_plaster_wall plastered_wall_04 white_plaster_02 worn_plaster_wall beige_wall_001 red_brick_03 brick_wall_10 factory_brick clay_roof_tiles roof_tiles_14 ceramic_roof_01 concrete_wall_004 concrete_floor_worn_001 asphalt_04 asphalt_02 interlocking_concrete_pavers concrete_pavement oak_veneer_01 mocha_oak_veneer wood_cabinet_worn_long rough_linen denim_fabric poly_wool_herringbone wool_boucle dirty_carpet large_floor_tiles_02 terrazzo_tiles brown_floor_tiles wood_floor_worn laminate_floor_03 herringbone_parquet leaves_forest_ground aerial_grass_rock grass_path_2 long_white_tiles rusty_painted_metal'.split()
H=[('kloofendal_48d_partly_cloudy_puresky','4k'),('qwantani_dusk_2_puresky','4k'),('qwantani_night_puresky','4k'),('qwantani_sunset_puresky','4k'),('kloofendal_43d_clear_puresky','2k'),('modern_buildings_night','4k')]
with ThreadPoolExecutor(12) as p: list(p.map(m,M));list(p.map(t,T));list(p.map(h,H))
