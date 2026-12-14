import json, html
M = json.load(open('/home/claude/psd/web/layers.json', encoding='utf-8'))
NAMES = {2: 'paper', 3: 'grid', 4: 'centre strip', 6: 'calendar sheet', 8: 'CVA', 9: 'Bartlett Design', 10: 'Mondrian', 11: 'name shadow',
         12: 'name', 13: 'calendar sheet', 14: 'octopus waving', 15: 'Bestfield Daydreamer', 16: 'UCL', 17: 'calendar sheet',
         18: 'paper texture', 20: 'octopus headphones', 21: 'Portfolio', 25: 'October faint', 26: 'October', 27: 'November faint',
         28: 'November', 29: 'doodles', 30: 'sticker cheering', 32: 'sticker crying', 34: 'sticker flying', 36: 'rat', 37: 'cat',
         38: 'house model', 39: 'fly', 40: 'plan corner', 41: 'film', 42: 'virtual reality', 43: 'game'}
LINKS = {41: ('#film', 'Film'), 42: ('#vr', 'Virtual reality'), 43: ('#game', 'Game')}
IDS = {39: 'fly', 37: 'cat', 38: 'house', 40: 'plan'}
SCRIPT_JSON = open('/home/claude/psd/film2/script.json', encoding='utf-8').read().replace('</', '<\\/')
WALLS = json.load(open('/home/claude/psd/copy/walls.json'))
WALLS_HTML = '\n'.join(f'<img class="ly wall" src="{o["f"]}" alt="" style="left:{o["x"]}px;top:{o["y"]}px;width:{o["w"]}px;height:{o["h"]}px">' for o in WALLS)
FILM3 = json.load(open('/home/claude/psd/film3.json'))
FILM3_HTML = '\n'.join(f'<svg class="ly f3 frame" data-full="{o["full"]}" data-fw="{o["fw"]}" data-fh="{o["fh"]}" data-w="{o["w"]}" data-h="{o["h"]}" viewBox="-14 -14 {o["w"]+28} {o["h"]+28}" style="left:{o["x"]-14}px;top:{o["y"]-14}px;width:{o["w"]+28}px;height:{o["h"]+28}px;overflow:visible;visibility:hidden" aria-hidden="true"><defs><clipPath id="fc{i}"><path class="clip"/></clipPath></defs><image href="{o["f"]}" x="0" y="0" width="{o["w"]}" height="{o["h"]}" preserveAspectRatio="none" clip-path="url(#fc{i})"/><path class="ink" fill="none" stroke="#2225cb" stroke-width="2.6" stroke-linejoin="round"/></svg>' for i, o in enumerate(FILM3))
BOARD = json.load(open('/home/claude/psd/film4p/board.json'))
BOARD_HTML = '\n'.join(f'<img class="ly fb" src="{o["f"]}" alt="" style="left:{o["x"]}px;top:{o["y"]}px;width:{o["w"]}px;height:{o["h"]}px;visibility:hidden;transition:none' + (';mix-blend-mode:multiply' if o['blend']=='multiply' else '') + '">' for o in BOARD)
GAME = json.load(open('/home/claude/psd/gameb/game.json'))
GLK = GAME['lake']
GAME_HTML = f'<canvas class="ly lake" width="{GLK["w"]}" height="{min(GLK["h"],1080-GLK["y"]+8)+16}" style="left:{GLK["x"]}px;top:{GLK["y"]-8}px;width:{GLK["w"]}px;height:{min(GLK["h"],1080-GLK["y"]+8)+16}px" aria-hidden="true"></canvas>\n' + '\n'.join(f'<img class="ly gitem" data-kind="{o["kind"]}" src="{o["f"]}" alt="" style="left:0;top:0;width:{o["w"]}px;height:{o["h"]}px;transition:none;will-change:transform" data-x="{o["x"]}" data-y="{o["y"]}">' for o in GAME['items'])
G2 = json.load(open('/home/claude/psd/game2/g2.json'))
GX = json.load(open('/home/claude/psd/game2/ext.json'))
SK = json.load(open('/home/claude/psd/game2/sketches.json'))
SKETCH_HTML = '\n'.join(f'<img class="ly gp2 sketch" src="{o["f"]}" alt="Character sketch" draggable="false" style="left:{o["x"]}px;top:{o["y"]}px;width:{o["w"]}px;height:{o["h"]}px;visibility:hidden">' for o in SK)
FL = json.load(open('/home/claude/psd/game2/film.json'))
FLX = FL['x'] + FL['cut'] - 40          # wrapper starts under the canister so film can slide in behind it
FILM_STRIP_HTML = (f'<div class="ly gp2 filmwrap" style="left:{FLX}px;top:{FL["y"]-FL["P"]}px;width:{FL["x"]+FL["w"]+FL["P"]-FLX}px;height:{FL["h"]+2*FL["P"]}px;overflow:hidden;visibility:hidden;transition:none" aria-label="Film strip, drag to pull out more frames">'
  f'<img class="filmmove" src="game1/filmend-sh.webp" alt="" style="position:absolute;left:{FL["x"]-FL["P"]-FLX}px;top:0;width:{FL["w"]+2*FL["P"]}px;height:{FL["h"]+2*FL["P"]}px;max-width:none">'
  f'<img class="filmmove" src="game1/filmstrip.webp" alt="" style="position:absolute;left:{FL["x"]-FLX}px;top:{FL["P"]}px;width:{FL["w"]}px;height:{FL["h"]}px;max-width:none"></div>'
  f'<img class="ly gp2" src="game1/canister.png" alt="" style="left:{FL["x"]}px;top:{FL["y"]}px;width:{FL["cut"]+10}px;height:{FL["h"]}px;visibility:hidden;transition:none;pointer-events:none">')
# game 2, laid out as GAME 2.psd: a browser window with the building and model photographs, a browser window with the map, and a notepad with the vole sketch
_PR=[('L10','The forest building from the car park'),('L13','The building with its brick skin torn open'),('L11','Trees growing against the building wall'),('L12','A brick wall split open by plants'),('L14','The site model: the building among trees')]
from PIL import Image as _I
_SZ={f:_I.open(f'/home/claude/psd/web/game2/q_{f}.webp').size for f,_ in _PR}
_PAD,_GAP,_CW,_CH=16,12,829,544
_H1=(_CW-2*_PAD-3*_GAP)/sum(_SZ[f][0]/_SZ[f][1] for f,_ in _PR[:4])   # four photographs in one row, all the same height
def _pr(f,alt,x,y,w,h):
    fw,fh=_SZ[f]
    return f'<img class="g2pr" src="game2/q_{f}.webp" alt="{alt}" draggable="false" data-full="game2/q_{f}.webp" data-fw="{fw}" data-fh="{fh}" style="left:{x:.1f}px;top:{y:.1f}px;width:{w:.1f}px;height:{h:.1f}px">'
_G=[]; _x=_PAD
for f,alt in _PR[:4]:
    w=_H1*_SZ[f][0]/_SZ[f][1]; _G.append(_pr(f,alt,_x,_PAD,w,_H1)); _x+=w+_GAP
_H2=_CH-2*_PAD-_H1-_GAP; _W2=_H2*_SZ['L14'][0]/_SZ['L14'][1]          # the site model underneath, centred
_G.append(_pr('L14',_PR[4][1],(_CW-_W2)/2,_PAD+_H1+_GAP,_W2,_H2))
_RF=[('r0','An office full of balloons above old computers'),('r1','A shop aisle under water, a television glowing'),('r2','Giant pink mushrooms in a meadow'),('r3','one room: a child in a cardboard box among abandoned electronics and weeds'),('r4','A foggy supermarket aisle with an empty trolley'),('r5','A phone box turned into a fish tank'),('r6','No signal: a figure lying in grass among old computers'),('r7','Giant stone frogs pouring waterfalls into a jungle pool'),('r8','A fishing boat among overgrown flooded buildings'),('r9','A rowing boat above a drowned city, birds overhead'),('r10','A girl on a grass-covered train in flooded ruins'),('r11','Windmills and towers half sunk in a green sea'),('r12','A dark forest at 4 AM, an axe in hand'),('r13','A cartoon raccoon in a mossy forest clearing')]
_RS={f:_I.open(f'/home/claude/psd/web/game2/{f}.webp').size for f,_ in _RF}
def _row(items,y,pad=14,gap=10):
    h=(_CW-2*pad-gap*(len(items)-1))/sum(_RS[f][0]/_RS[f][1] for f,_ in items); x=pad; o=''
    for f,alt in items:
        w=h*_RS[f][0]/_RS[f][1]; fw,fh=_RS[f]
        o+=f'<img class="g2pr" src="game2/{f}.webp" alt="{alt}" draggable="false" data-full="game2/{f}.webp" data-fw="{fw}" data-fh="{fh}" style="left:{x:.1f}px;top:{y:.1f}px;width:{w:.1f}px;height:{h:.1f}px">'; x+=w+gap
    return o,h
_REF=''; _ry=12
for _grp in ([0,1,2,3],[4,5,6],[7,8,10],[9,11,12,13]):   # justified rows, scrolled inside the window
    _o,_h=_row([_RF[i] for i in _grp],_ry); _REF+=_o; _ry+=_h+10
_RH=_ry+2
G2N_HTML = ('<img class="ly gp2" src="game2/winL.webp" alt="" draggable="false" style="left:45px;top:25px;width:887px;height:677px;visibility:hidden;transition:none">'
  '<div class="ly gp2 g2pg" role="region" aria-label="Photographs of the building and the site model, click one to enlarge" style="left:69px;top:109px;width:829px;height:544px;visibility:hidden;transition:none">'
  + '<div class="g2ph">' + ''.join(_G) + '</div>'
  '<div class="g2lm" aria-label="Satellite map of the site around Quioccasin Road. Drag to look around; click the red pin for the building">'
  '<div class="g2mc" style="left:-315px;top:-288px"><img src="game2/map.webp" alt="" draggable="false">'
  '<button class="g2pin" aria-label="West End Presbyterian Church: show the building" style="left:700px;top:522px"><i></i></button></div></div></div>'
  '<button class="ly gp2 g2addr" aria-label="Back to the map" style="left:113px;top:87px;width:314px;height:15px;visibility:hidden;transition:none">maps \u203a Quioccasin Rd</button>'
  '<img class="ly gp2" src="game2/winR.webp" alt="" draggable="false" style="left:994px;top:25px;width:887px;height:677px;visibility:hidden;transition:none">'
  '<div class="ly gp2 g2pg g2ref" role="region" aria-label="Reference photographs for the atmosphere, click one to enlarge" style="left:1017px;top:109px;width:829px;height:544px;visibility:hidden;transition:none"><div class="g2rin" style="height:{_RH:.0f}px">'.format(_RH=_RH) + _REF + '</div></div>'
  '<div class="ly gp2 g2rtrack" aria-hidden="true" style="left:1847px;top:125px;width:14px;height:536px;visibility:hidden;transition:none"><i></i></div>'
  '<img class="ly gp2 g2note" src="game2/notepadF.webp" alt="" draggable="false" style="left:17px;top:628px;width:578px;height:387px;visibility:hidden;transition:none;z-index:5">'
  '<div class="ly gp2 g2anim" role="region" aria-label="Creature sketches: press and drag down for the next one, up for the one before" tabindex="0" style="left:27px;top:682px;width:540px;height:304px;visibility:hidden;transition:none;z-index:6">'
  + ''.join(f'<img src="game2/a_{k}.webp" alt="Sketch of the {n}" draggable="false">' for k,n in [('vole','Dissociated Vole'),('raccoon','Raccoon'),('slug','Gray Mold Slug'),('snake','Mutated Garter Snake')])
  + '</div><div class="ly gp2 g2thumb" aria-hidden="true" style="left:569px;top:700px;width:21px;height:67px;visibility:hidden;transition:none;z-index:6"></div>')
G3_HTML = '<img class="ly gp3" src="game1/g3shadow.webp" alt="" style="left:0;top:0;width:1920px;height:1080px;visibility:hidden;transition:none;mix-blend-mode:multiply"><img class="ly gp3" src="game1/g3content.webp" alt="Game design flowcharts and reference board" style="left:0;top:0;width:1920px;height:1080px;visibility:hidden;transition:none">'
VRJ = json.load(open('/home/claude/psd/vr/vr.json',encoding='utf-8'))
VRFACE = {'cat4': -1, 'cat6': 1, 'cat8': -1, 'rat5': -1, 'rat7': 1, 'rat9': -1}
VR_HTML = '\n'.join(f'<img class="ly vra {o["kind"]}" data-face="{VRFACE.get(o["f"][3:-5],1)}" src="{o["f"]}" alt="" draggable="false" style="left:{o["x"]}px;top:{o["y"]}px;width:{o["w"]}px;height:{o["h"]}px">' for o in VRJ if o['f'] not in ('vr/cat6.webp','vr/rat7.webp'))
VR2J = json.load(open('/home/claude/psd/vr2/vr2.json'))
VR2_SETS = [None,   # pair 0: the ceiling + project card (below)
  dict(img='vr/emblem1.jpg', alt='Carved shield with two blue wolves on gold, from the ceiling',
       title='The C&aacute;rdenas wolves', body='<p>Two blue wolves on gold identify Gutierre&rsquo;s family.</p>'),
  dict(img='vr/emblem2.jpg', alt='Shield with two castles on red and a lion on silver, from the ceiling',
       title='The Enr&iacute;quez arms', body='<p>Two castles on red and a lion on silver identify Teresa&rsquo;s family.</p>'),
  dict(img='vr/emblem3.jpg', alt='Gilded star-shaped boss that may be a thistle, from the ceiling',
       title='A possible thistle', body='<p><i>Cardo</i>, Spanish for thistle, may echo the surname C&aacute;rdenas.</p>'),
  dict(img='vr/emblem4.jpg', alt='Carved floriated letter S on the ceiling',
       title='The floriated S', body='<p>The letters flanking the shield recall a story told at court.</p>'
         '<p class="s">Mariam Rosser-Owen recounts how Isabella asked Gutierre to point out Ferdinand. He replied, &ldquo;Ese&rdquo; (&ldquo;that one&rdquo;). <i>Ese</i> is also the Spanish name for S. The story goes that Gutierre won the right to add the letters to his arms.</p>'
         '<p class="c">Looking up, guests could recognise their hosts&rsquo; lineage, rank and ties to the Crown.</p>'),
  dict(img='vr/frieze.jpg', fit=True, alt='Plaster frieze fragment with Arabic lettering; a red box marks the letter mim',
       cap='Palace frieze fragment, V&amp;A, A.36-1936<br>Inscription research by Julie Marquer, V&amp;A, 2023',
       kicker='The inscription below the ceiling', title='&ldquo;You drink out of happiness&rdquo;',
       body='<p class="tr"><i>wa tashrab&#363;na min al-sur&#363;r</i></p><p class="ar" lang="ar" dir="rtl">&#1608;&#1578;&#1588;&#1585;&#1576;&#1608;&#1606; &#1605;&#1606; &#1575;&#1604;&#1587;&#1585;&#1608;&#1585;</p>'
         '<p class="s">The Arabic phrase ran around the room on a plaster frieze beneath the ceiling. The box marks the letter m&#299;m.</p>'
         '<p class="s">&ldquo;You&rdquo; is plural. Julie Marquer suggests that it addresses the guests drinking together beneath the ceiling.</p>'
         '<p class="c">Servants poured the wine and cleared the plates. What did the banquet look like from their side of the table?</p>'),
]
def _vr2(o,pair=0):
    side='l' if o['x']<960 else 'r'
    cx,cy,cw,ch=o['px']-o['x']+46,o['py']-o['y']+50,o['pw']-92,o['ph']-100
    S=VR2_SETS[pair]
    if S and side=='l':
        inner=(f'<figure class="vrfig{" fit" if S.get("fit") else ""}" style="left:{cx}px;top:{cy}px;width:{cw}px;height:{ch}px">'
               f'<img src="{S["img"]}" alt="{S["alt"]}"><figcaption>{S.get("cap",S["title"])}</figcaption></figure>')
    elif S:
        inner=(f'<div class="vrtext em" style="left:{cx}px;top:{cy}px;width:{cw}px;height:{ch}px">'
               f'<p class="k">{S.get("kicker","Family emblems on the ceiling")}</p><h3>{S["title"]}</h3>{S["body"]}</div>')
    elif side=='l':
        inner=(f'<figure class="vrfig" style="left:{cx}px;top:{cy}px;width:{cw}px;height:{ch}px">'
               '<img src="vr/ceiling.jpg" alt="The Torrijos ceiling, a gilded octagonal wooden dome seen from below">'
               '<figcaption>The Torrijos Ceiling</figcaption></figure>')
    else:
        inner=(f'<div class="vrtext" style="left:{cx}px;top:{cy}px;width:{cw}px;height:{ch}px">'
               '<p class="k">VR project &middot; @ Daydreamer</p>'
               '<h3>Immersive Film &amp; the Torrijos Ceiling</h3>'
               '<p class="d">16 October &ndash; 27 November 2026</p>'
               '<p class="n"><b>Juan</b><br>Guti&eacute;rre de C&aacute;rdenas<br>Teresa Enr&iacute;quez<br>Ferdinand and Isabella</p></div>')
    return (f'<div class="vrp {side}" data-pair="{pair}" style="left:{o["x"]}px;top:{o["y"]}px;width:{o["w"]}px;height:{o["h"]}px">'
            f'<img class="vrsheet" src="{o["f"]}" alt="" draggable="false">{inner}</div>')
VR2_PAIRS = len(VR2_SETS)
VR2_HTML = ''.join(_vr2(o,k) for k in range(VR2_PAIRS) for o in VR2J)
G3J = json.load(open('/home/claude/psd/game3/g3.json'))
G3FL = [dict(f='game1/g3flowA.jpg',fw=2600,fh=1719,cx=77,cy=124,cw=878,ch=580),dict(f='game1/g3flowB.jpg',fw=2600,fh=1205,cx=30,cy=482,cw=920,ch=427)]
G3FL=[dict(f='game1/g3flowA_p.jpg',fw=1680,fh=1148,cx=26+27,cy=15+97,cw=930,ch=606,vid='game1/g3flowA.mp4'),dict(f='game1/g3flowB_p.jpg',fw=1680,fh=1148,cx=0+27,cy=299+97,cw=930,ch=606,vid='game1/g3flowB.mp4')]
G3_HTML += ''.join(f'<img class="ly gp3 g3win" src="{o["f"]}" alt="Game flowchart window" draggable="false" data-full="{G3FL[i]["f"]}"{' data-vid="'+G3FL[i]['vid']+'"' if G3FL[i].get('vid') else ''} data-fw="{G3FL[i]["fw"]}" data-fh="{G3FL[i]["fh"]}" data-c="{G3FL[i]["cx"]-o["x"]},{G3FL[i]["cy"]-o["y"]},{G3FL[i]["cw"]},{G3FL[i]["ch"]}" style="left:{o["x"]}px;top:{o["y"]}px;width:{o["w"]}px;height:{o["h"]}px;visibility:hidden;transition:none;z-index:{5+i}">' for i,o in enumerate(G3J['win']))
G3_HTML += ''.join(f'<video class="ly gp3 g3wv" src="{G3FL[i]["vid"]}" poster="{G3FL[i]["f"]}" muted playsinline preload="none" aria-label="{lab}" style="left:{G3FL[i]["cx"]}px;top:{G3FL[i]["cy"]}px;width:930px;height:606px;visibility:hidden;transition:none;z-index:{5+i}"></video>' for i,lab in enumerate(['Animated room-flow map: rooms, combat and the three-way choice','Animated run-progression map: levels 1 to 5, the route choice and meta unlocks']))
_P = dict(G3J['panel'])
# more reference images, laid out under the original board in justified rows (same 14px margin and 19px gutter)
_G3N=[('g3n0','Pixel dungeon: a fight in a dark stone room'),('g3n1','Pixel dungeon: the pause screen with collected buffs'),('g3n2','Voxel diorama: an overgrown street corner under a lamp'),('g3n3','Voxel dioramas: a spooky pier and a yellow willow island'),('g3n4','Pixel ruins overgrown with green vines'),('g3n5','Pixel caverns lit in green'),('g3n6','Pixel ruins in grey fog with green plants')]
_G3S={f:_I.open(f'/home/claude/psd/web/game1/{f}.webp').size for f,_ in _G3N}
_G3X=''; _gy=1046
for _grp in ([0,1],[2,3],[4,5,6]):
    _h=(784-19*(len(_grp)-1))/sum(_G3S[_G3N[i][0]][0]/_G3S[_G3N[i][0]][1] for i in _grp); _x=14
    for i in _grp:
        f,alt=_G3N[i]; fw,fh=_G3S[f]; w=_h*fw/fh
        _G3X+=f'<div class="g3ph" role="button" aria-label="Enlarge photo: {alt}" data-full="game1/{f}.webp" data-fw="{fw}" data-fh="{fh}" style="left:{_x:.1f}px;top:{_gy:.1f}px;width:{w:.1f}px;height:{_h:.1f}px"><img src="game1/{f}.webp" alt="" loading="lazy" draggable="false"></div>'; _x+=w+19
    _gy+=_h+19
_P['sh']=round(_gy-19+16)
G3_HTML += ('<div class="ly gp4" aria-hidden="true" style="left:0;top:0;width:1px;height:1px;visibility:hidden"></div>'   # game 4, laid out as GAME4.psd: three app icons, two browser windows, a taskbar
  '<div class="ly gp4 g4w" data-w="0" style="left:289px;top:44px;width:740px;height:846px;visibility:hidden" role="dialog" aria-label="Window 1"><div class="g4body"><p class="g4ph"></p><div class="g4c" data-app="waters"><div class="g4hd"><b>Waters</b><span>Room 03 \u00b7 final render</span></div><img class="g4hero" src="game1/w_color.webp" alt="Colour render: an isometric ruined room flooded through a broken floor, with a lookout tower, a pylon, a water tank and pink undergrowth" draggable="false" loading="lazy"><div class="g4txt"><h3>The flooded room</h3><p>Water has broken through the floor of a ruined room. A lookout tower stands in the pool, a pylon and a water tank rise behind the crumbling walls, and pink undergrowth spills over the cracked tiles.</p><p>The water is drawn as flat, toon-shaded ripples so it sits in the same hand-made world as the stone and the plants.</p><p class="g4tags"><span>Blender</span><span>Toon water shader</span><span>Isometric diorama</span></p></div></div><div class="g4c" data-app="fungi"><div class="g4hd"><b>Fungi</b><span>Room 02 \u00b7 final render</span></div><img class="g4hero" src="game1/m_color.webp" alt="Colour render: an isometric ruined room with crumbling stone walls, giant pink and violet mushrooms and lilac undergrowth" draggable="false" loading="lazy"><div class="g4txt"><h3>The mushroom room</h3><p>Giant mushrooms have taken over a ruined room. Pink caps tower over the broken stone walls, and smaller violet fungi sprout between the floor tiles and the lilac undergrowth.</p><p>The scale is flipped: the fungi are the architecture now, and the room is just the pot they grow in.</p><p class="g4tags"><span>Blender</span><span>Low-poly</span><span>Isometric diorama</span></p></div></div><div class="g4c" data-app="forest"><div class="g4hd"><b>Forest</b><span>Room 01 \u00b7 final render</span></div><img class="g4hero" src="game1/f_color.webp" alt="Colour render: an isometric ruined room overgrown with lilac grass, purple and green pines, and an abandoned peach-coloured car" draggable="false" loading="lazy"><div class="g4txt"><h3>The overgrown room</h3><p>A ruined room handed back to the forest. Pines push up through the floor tiles, an abandoned car sinks into the grass, and the walls crumble open to the sky.</p><p>The palette of lavender, mint and peach keeps the decay soft, closer to a daydream than a wasteland.</p><p class="g4tags"><span>Blender</span><span>Low-poly</span><span>Isometric diorama</span></p></div></div></div><img src="game1/g4win.webp" alt="" draggable="false"></div><div class="ly gp4 g4w" data-w="1" style="left:1131px;top:44px;width:740px;height:846px;visibility:hidden" role="dialog" aria-label="Window 2"><div class="g4body"><p class="g4ph"></p><div class="g4c" data-app="waters"><div class="g4hd"><b>Workflow</b><span>Water shader \u2192 render \u2192 grey-box</span></div><figure class="g4vid"><video src="game1/w_water.mp4" poster="game1/w_water.jpg" muted loop playsinline preload="none"></video><figcaption>01 \u00b7 Building the water shader in Blender</figcaption></figure><div class="g4row"><figure class="g4vid" style="flex:1.778 1 0"><video src="game1/w_render.mp4" poster="game1/w_render.jpg" muted loop playsinline preload="none"></video><figcaption>02 \u00b7 Water surface, render test</figcaption></figure><figure class="g4vid" style="flex:1 1 0"><video src="game1/w_loop.mp4" poster="game1/w_loop.jpg" muted loop playsinline preload="none" style="aspect-ratio:1/1"></video><figcaption>03 \u00b7 Grey-box, iso view</figcaption></figure></div></div><div class="g4c g4m" data-app="fungi"><div class="g4hd"><b>Workflow</b><span>Materials \u2192 modelling \u2192 grey-box</span></div><figure class="g4vid"><video src="game1/m_model.mp4" poster="game1/m_model.jpg" muted loop playsinline preload="none"></video><figcaption>01 \u00b7 Modelling the mushrooms in Blender</figcaption></figure><div class="g4row"><figure class="g4vid" style="flex:1.778 1 0"><video src="game1/m_grow.mp4" poster="game1/m_grow.jpg" muted loop playsinline preload="none"></video><figcaption>02 \u00b7 Ground, tile and grass materials</figcaption></figure><figure style="flex:.969 1 0"><img src="game1/m_iso.webp" alt="Grey-box model of the mushroom room from above: giant mushrooms, boxes, a desk, a log and rocks on grass" loading="lazy" draggable="false"><figcaption>03 \u00b7 Grey-box, iso view</figcaption></figure></div></div><div class="g4c" data-app="forest"><div class="g4hd"><b>Workflow</b><span>Grey-box \u2192 grass pass</span></div><figure class="g4vid"><video src="game1/f_grass.mp4" poster="game1/f_grass.jpg" muted loop playsinline preload="none"></video><figcaption>01 \u00b7 Building the grass in Blender</figcaption></figure><div class="g4row"><figure style="flex:1 1 0"><img src="game1/f_iso.webp" alt="Grey-box model of the forest room seen from above: pines, a fallen log, a car and a campfire" loading="lazy" draggable="false"><figcaption>02 \u00b7 Grey-box, iso view</figcaption></figure><figure style="flex:1.805 1 0"><img src="game1/f_eye.webp" alt="Grey-box model at eye level: grass in front of pines and a fallen log" loading="lazy" draggable="false"><figcaption>03 \u00b7 Grey-box, eye level</figcaption></figure></div></div></div><img src="game1/g4win.webp" alt="" draggable="false"></div><button class="ly gp4 g4app" data-app="forest" aria-label="Open Forest" style="left:24px;top:42px;width:195px;height:237px;visibility:hidden;transition:none"><img src="game1/g4icon1.webp" alt="App icon: a ruined room with a car under purple pines" draggable="false"><span>Forest</span></button><button class="ly gp4 g4app" data-app="fungi" aria-label="Open Fungi" style="left:24px;top:385px;width:195px;height:211px;visibility:hidden;transition:none"><img src="game1/g4icon2.webp" alt="App icon: giant pink mushrooms in a ruined room" draggable="false"><span>Fungi</span></button><button class="ly gp4 g4app" data-app="waters" aria-label="Open Waters" style="left:24px;top:718px;width:195px;height:218px;visibility:hidden;transition:none"><img src="game1/g4icon3.webp" alt="App icon: a water tower over a flooded ruin" draggable="false"><span>Waters</span></button>'
  '')
G3_HTML += (f'<div class="ly gp3 g3panel" style="left:{_P["x"]}px;top:{_P["y"]}px;width:{_P["w"]}px;height:{_P["h"]}px;visibility:hidden;transition:none" aria-label="Photo board, drag up and down to scroll">'
  f'<div class="g3scroll" style="height:{_P["sh"]}px"><img src="game1/g3strip.webp" alt="" draggable="false" style="position:absolute;left:0;top:0;width:{_P["w"]}px;height:{_P["sh"]}px">'
  + ''.join(f'<div class="g3ph" role="button" aria-label="Enlarge photo" data-full="{o["f"]}" data-fw="{o["fw"]}" data-fh="{o["fh"]}" style="left:{o["x"]-_P["x"]}px;top:{o["y"]-_P["y"]}px;width:{o["w"]}px;height:{o["h"]}px"></div>' for o in G3J['ph'])
  + _G3X + '</div><div class="g3bar"><i></i></div></div>')
G2_HTML = f'<img class="ly gp2" src="game1/g2ext-sh.webp" alt="" style="left:{GX["x"]}px;top:{GX["y"]}px;width:{GX["w"]}px;height:{GX["h"]}px;visibility:hidden;transition:none;mix-blend-mode:multiply"><img class="ly gp2" src="game1/g2ext.webp" alt="" style="left:{GX["x"]}px;top:{GX["y"]}px;width:{GX["w"]}px;height:{GX["h"]}px;visibility:hidden;transition:none">' + f'<img class="ly gp2" src="{G2["f"]}" alt="" style="left:{G2["x"]}px;top:{G2["y"]}px;width:{G2["w"]}px;height:{G2["h"]}px;visibility:hidden;transition:none">'
FILM2 = json.load(open('/home/claude/psd/film2/film2.json'))
# film 3, laid out as FILM 3.psd: three folders one behind another, a document tucked into each of the back two. Click a document to pull it out and read it.
_CB=json.load(open('/home/claude/psd/film3n/cab1.json'))
_ST=[(150,70,9),(40,300,-6),(440,200,20),(1530,170,-11),(300,700,7),(1460,610,4),(1420,330,-16),(60,780,25),(1440,860,-3),(1660,380,14)]   # where each block floats before it goes in (x, y, tilt), scattered unevenly
_TX={1:'Studio',5:'Office space',0:'Architect',3:'Art historian',4:'Woodworking art',8:'Working together'}
F5_HTML=('<img class="ly f5n f5cab" src="film5/cab1.webp" alt="Movable bookcase, front elevation in the De Stijl manner: blue frame, white, navy, bright blue, lavender and yellow panels, a red rail, on three castors" draggable="false" style="left:538px;top:110px;width:844px;height:764px;z-index:10;visibility:hidden;transition:none">'
  + ''.join(f'<div class="ly f5n f5blk" data-i="{c["i"]}" data-cx="{c["cx"]}" data-cy="{c["cy"]}" data-sx="{_ST[c["i"]][0]}" data-sy="{_ST[c["i"]][1]}" role="button" tabindex="0" aria-label="{_TX.get(c["i"],"Block "+str(c["i"]+1))}: drag it into the bookcase" style="left:{_ST[c["i"]][0]}px;top:{_ST[c["i"]][1]}px;width:{c["w"]}px;height:{c["h"]}px;z-index:12;--r:{_ST[c["i"]][2]}deg;--amp:{10+(c["i"]*7)%17}px;--dur:{6+(c["i"]*37)%9:.1f}s;--del:-{c["i"]*1.7:.1f}s;--fs:{min(32,c["h"]*.34,(c["w"]-16)/max([1]+[len(w) for w in _TX.get(c["i"],"").split()])*1.9):.0f}px;visibility:hidden;transition:none" data-hz="{1 if c["w"]>=c["h"] else 0}"><i class="or" style="background-image:url(film5/b{c["i"]}.webp)"></i><i class="pw" style="background-image:url(film5/p{c["i"]}.webp)"></i>{"<span>"+_TX[c["i"]]+"</span>" if c["i"] in _TX else ""}</div>' for c in _CB))
_DA1=open('/home/claude/psd/film3n/docA1.html').read(); _DA2=open('/home/claude/psd/film3n/docA2.html').read(); _DB=open('/home/claude/psd/film3n/sheets.html').read()
_V='visibility:hidden;transition:none'
FILM2_HTML = ''.join([
  f'<div class="ly f2 f3fold" aria-hidden="true" style="top:723px;height:calc(397px + var(--my,0px) + 4px);z-index:1;background:url(film3/fold3_mid.webp) 50% 0/1840px 397px no-repeat,url(film3/fold3_fill.webp) 0 0/200px 397px repeat-x,#d6cdbd;{_V}"></div>',
  f'<div class="ly f2 f3doc docB" role="button" tabindex="0" aria-label="Script, first draft, 11 pages: pull it out of the folder, then click to turn the pages" data-slot="801" data-rot="0" style="left:913px;top:651px;width:1074px;height:518px;z-index:3;{_V}"><div class="lift">{_DB}</div></div>',
  f'<div class="ly f2 f3fold" aria-hidden="true" style="top:801px;height:calc(319px + var(--my,0px) + 4px);z-index:4;background:url(film3/fold2_mid.webp) 50% 0/1840px 319px no-repeat,url(film3/fold2_fill.webp) 0 0/200px 319px repeat-x,#d6cdbd;{_V}"></div>',
  f'<div class="ly f2 f3doc docA pg2" role="button" tabindex="0" aria-label="Story concept, page 2: pull it out of the folder" data-slot="884" data-rot="-4" style="left:96px;top:688px;width:960px;height:540px;z-index:5;transform:rotate(-4deg);{_V}"><div class="lift"><img src="film3/a_p2.webp" alt="" draggable="false"><div class="txt">{_DA2}</div></div></div>',
  f'<div class="ly f2 f3doc docA" role="button" tabindex="0" aria-label="Story concept, page 1: pull it out of the folder" data-slot="884" data-rot="0" style="left:40px;top:716px;width:960px;height:540px;z-index:6;{_V}"><div class="lift"><img src="film3/a_p1.webp" alt="" draggable="false"><div class="txt">{_DA1}</div></div></div>',
  f'<div class="ly f2 f3fold" aria-hidden="true" style="top:884px;height:calc(236px + var(--my,0px) + 4px);z-index:7;background:url(film3/fold1_mid.webp) 50% 0/1840px 236px no-repeat,url(film3/fold1_fill.webp) 0 0/200px 236px repeat-x,#d6cdbd;{_V}"></div>',
  f'<div class="ly f2 f3dim" aria-hidden="true" style="left:-2000px;top:-1000px;width:5920px;height:3080px;z-index:40;{_V}"></div>'])
FILM = json.load(open('/home/claude/psd/film/film.json', encoding='utf-8'))
K, OX, OY = .8, 960 * .2, -20       # sheet drawn at 80% so the whole 1403px-tall page fits the 1080 frame
FILM_HTML = '\n'.join(f'<img class="ly" src="{o["f"]}" alt="" style="left:{o["x"]*K+OX:.1f}px;top:{o["y"]*K+OY:.1f}px;width:{o["w"]*K:.1f}px;height:{o["h"]*K:.1f}px' + (f';mix-blend-mode:{o["blend"]}' if o['blend'] != 'normal' else '') + (f';opacity:{o["o"]}' if o['o'] < 1 else '') + f';transform-origin:{960-(o["x"]*K+OX):.1f}px {34.4-(o["y"]*K+OY):.1f}px' + '">' for o in FILM)
FILM_HTML += f'\n<div class="sheet-hit" style="left:{454*K+OX:.1f}px;top:{68*K+OY:.1f}px;width:{1012*K:.1f}px;height:{1267*K:.1f}px"></div>'
LIFT = {30, 32, 34, 41, 42, 43, 36}
EXT = []
W = 8 + 359*10; TOP = 6 + 90*12; BOT = 91*12
def ext(x, y, w, h, img, bx=0, by=0):
    EXT.append(f'<div class="ext" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;background-image:url(layers/{img});background-position:{bx}px {by}px"></div>')
# sides: grid lines continue at -8 (left) and 1925 (right); top/bottom bands follow the paper's top and bottom rows
ext(-W, 0, W, 1080, 'ext-side.webp'); ext(1920, 0, W, 1080, 'ext-side.webp', 5)
for (x, w, bx) in [(-W, W, 0), (0, 1920, 37), (1920, W, 5)]:
    ext(x, -TOP, w, TOP, 'ext-top.webp', bx); ext(x, 1080, w, BOT, 'ext-bot.webp', bx)
items = EXT[:]
for z, l in enumerate(M['layers']):
    key = f"L{l['psd']}"; nm = NAMES.get(l['psd'], l['name'])
    for s in l['shadows']:
        items.append(f'<img class="ly sh" data-g="{key}" src="{s["file"]}" alt="" style="left:{s["left"]}px;top:{s["top"]}px;width:{s["w"]}px;height:{s["h"]}px;mix-blend-mode:multiply">')
    st = f'left:{l["left"]}px;top:{l["top"]}px;width:{l["w"]}px;height:{l["h"]}px' + (f';mix-blend-mode:{l["blend"]}' if l['blend'] != 'normal' else '')
    cls = 'ly' + (' lift' if l['psd'] in LIFT else '')
    if l['psd'] in LINKS:
        href, lab = LINKS[l['psd']]
        items.append(f'<a class="{cls} bub" data-g="{key}" href="{href}" aria-label="{lab}" style="{st}"><img src="{l["file"]}" alt=""></a>')
    else:
        if l['psd'] in IDS: cls += f'" id="{IDS[l["psd"]]}'
        items.append(f'<img class="{cls}" data-g="{key}" data-name="{html.escape(nm)}" src="{l["file"]}" alt="" style="{st}">')
page = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Junhao Liang Portfolio</title>
<meta name="claude:search" content="An architecture student's interactive portfolio laid out as a hand-made desk calendar with stickers, models and animals. Visitors click through to film pages, including a 3D model of the Schröder House they can press and drag to turn. Collage style on paper with a blue grid.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Roboto+Condensed:wght@400&family=Gochi+Hand&family=EB+Garamond:ital,wght@0,400;0,500;0,600;0,700;1,400;1,600&display=swap">
<style>
/* VOICE  the user's own Photoshop homepage, layer for layer
   IDEA   a desk calendar for Oct–Nov 2026 with stickers, the Schröder house model and animals left on it
   PICTURE every PSD layer as its own element, effects baked in, shadows kept as multiply layers
   COLOUR and TYPE  exactly as designed in 首页.psd (text is rasterised from the PSD)
   LAYOUT a fixed 1920×1080 artboard scaled to fit the window */
:root{{color-scheme:light}}
html,body{{margin:0;height:100%;background:#f3f1e2;overflow:hidden}}
#fit,.pg{{position:fixed;inset:0;overflow:hidden}}
.pg{{background:#f3f1e2;opacity:0;visibility:hidden;transition:opacity .45s ease,visibility 0s .45s}}
.pg.on{{opacity:1;visibility:visible;transition:opacity .45s ease}}
.pg.snap{{transition:none!important}}
.art2{{position:absolute;left:50%;top:50%;width:1920px;height:1080px;transform-origin:50% 50%}}
.menu{{position:absolute;z-index:5;left:calc(24px*var(--s,1) + env(safe-area-inset-left,0px));top:calc(18px*var(--s,1) + env(safe-area-inset-top,0px));font:500 calc(20px*var(--s,1))/1 "Helvetica Neue",Helvetica,Arial,sans-serif;letter-spacing:.01em;color:#002fa7;text-decoration:none}}
.menu:hover,.menu:focus-visible{{text-decoration:underline;text-decoration-thickness:2px;text-underline-offset:4px}}
.sheet{{display:contents}}
.sheet-hit{{position:absolute;z-index:2}}
.sheet.sway .ly{{animation:sway 3s ease-in-out infinite}}
@keyframes sway{{0%{{transform:rotate(0)}}25%{{transform:rotate(.7deg)}}75%{{transform:rotate(-.7deg)}}100%{{transform:rotate(0)}}}}
#art{{position:absolute;left:50%;top:50%;width:1920px;height:1080px;transform-origin:50% 50%;background:#fff}}
.ext{{position:absolute;background-repeat:repeat;pointer-events:none}}
.ly{{position:absolute;display:block;max-width:none;user-select:none;-webkit-user-drag:none;transition:transform .35s cubic-bezier(.3,1.6,.5,1)}}
.ly img{{display:block;width:100%;height:100%}}
.bub{{cursor:pointer}}
@keyframes drift{{0%,100%{{translate:0 0;rotate:0deg}}50%{{translate:var(--dx,0) var(--dy,-6px);rotate:var(--dr,0deg)}}}}
.drift{{animation:drift var(--t,5s) ease-in-out var(--d,0s) infinite}}
@media (prefers-reduced-motion: reduce){{.drift{{animation:none}}}}
.deck{{pointer-events:none}}
.card{{position:absolute;left:871px;top:43px;width:1074px;height:518px;box-sizing:border-box;padding:34px 44px 46px 22px;overflow:hidden;background:url(film2/card0.webp) 0 0/100% 100%;
  filter:brightness(var(--dim,1)) drop-shadow(6px -5px 3px rgba(0,0,208,.55));pointer-events:auto;cursor:pointer;outline:none;
  font:25px/26px "EB Garamond",Garamond,"Times New Roman",serif;color:#1a1a1a;
  transition:transform .55s cubic-bezier(.3,.9,.3,1),filter .55s}}
.card:nth-child(even){{background-image:url(film2/card1.webp)}}
.card p{{margin:0 0 var(--gap,20px)}}
.card p.h{{font-weight:500;letter-spacing:.02em}}
.card p:first-child{{font-style:italic}}
.card .pg-no{{position:absolute;right:30px;bottom:22px;font-size:17px;color:#0000d0;letter-spacing:.04em}}
.card .todo{{color:#7a7468}}
.card:focus-visible{{outline:3px solid #002fa7;outline-offset:4px}}
.frame{{cursor:zoom-in}}
/* film 3: what the octopus imagines, in a wobbly thought frame */
.dreambox{{cursor:pointer;user-select:none}}
.dpage{{position:absolute;inset:0;display:flex;flex-direction:column;opacity:0;visibility:hidden;pointer-events:none}}
.dpage.on{{opacity:1;visibility:inherit}}
.dimg{{flex:1;min-height:0;display:flex;gap:22px;align-items:center;justify-content:center}}
.dimg img{{max-width:100%;max-height:100%;object-fit:contain;min-width:0;flex:1 1 0;height:100%}}
.dcap{{flex:none;margin-top:18px;padding-top:14px;border-top:2px solid rgba(0,47,167,.3);display:flex;align-items:baseline;gap:18px;white-space:nowrap;font:500 38px/1.15 "EB Garamond",Garamond,Georgia,serif;color:#00237d}}
.dcap b{{font-weight:700;font-size:22px;letter-spacing:.18em;vertical-align:6px}}
.dcap i{{font-size:26px;color:#4a4436;margin-left:6px;white-space:normal}}
.dnum{{position:absolute;right:4px;bottom:-34px;font:italic 22px/1 "EB Garamond",Garamond,Georgia,serif;color:#5b5b6b}}
.darr{{position:absolute;right:-40px;font:600 30px/1 "EB Garamond",Georgia,serif;color:#2225cb;opacity:.45}}
.darr.up{{top:4px}} .darr.dn{{bottom:4px}}
.dream.bub{{animation:bubfloat 4.6s ease-in-out infinite}}
.dream.bub:nth-of-type(2n){{animation-duration:5.4s;animation-delay:-1.3s}}
@keyframes bubfloat{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(-7px)}}}}   /* transform, not translate: the page slide moves them with translate */
#lb{{position:fixed;inset:0;z-index:90;display:none;background:rgba(236,236,226,.86);cursor:zoom-out}}
#lb.on{{display:block}}
#lb img,#lb video{{position:absolute;left:0;top:0;transform-origin:0 0;box-shadow:0 18px 60px rgba(20,30,120,.25);background:#fff;border-radius:6px;transition:transform .45s cubic-bezier(.2,.8,.2,1)}}
#lb .x{{position:absolute;right:calc(18px + env(safe-area-inset-right,0px));top:calc(14px + env(safe-area-inset-top,0px));font:500 15px/1 "Helvetica Neue",Helvetica,Arial,sans-serif;color:#002fa7;background:none;border:0;cursor:pointer}}
.f5blk{{cursor:grab;touch-action:none;outline:none;box-shadow:0 2px 0 rgba(120,40,20,.12);animation:f5h var(--dur) ease-in-out var(--del) infinite}}
.f5blk[data-hz="0"]{{animation-name:f5v}}
@keyframes f5h{{0%,100%{{transform:translateX(calc(-1*var(--amp))) rotate(var(--r))}}50%{{transform:translateX(var(--amp)) rotate(calc(var(--r) + 2deg))}}}}
@keyframes f5v{{0%,100%{{transform:translateY(calc(-1*var(--amp))) rotate(var(--r))}}50%{{transform:translateY(var(--amp)) rotate(calc(var(--r) - 2deg))}}}}
.f5blk i{{position:absolute;inset:0;background-size:cover;transition:opacity .45s}}
.f5blk .pw{{opacity:0}}
.f5blk.in .pw{{opacity:1}}
.f5blk span{{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;text-align:center;padding:4px 8px;font:400 var(--fs)/1 "Gochi Hand","Comic Sans MS",cursive;color:#fff8ef;letter-spacing:.01em;text-shadow:0 1px 0 rgba(150,50,20,.35);transition:color .45s;pointer-events:none;user-select:none}}
.f5blk.in span{{color:#002FA7;text-shadow:none}}
.f5blk.drag{{animation:none;transform:rotate(var(--r));cursor:grabbing;z-index:30!important;box-shadow:0 10px 24px rgba(0,30,90,.25)}}
.f5blk.in{{animation:none;transform:none;z-index:5!important;box-shadow:none}}
.f5blk.snap{{transition:left .35s cubic-bezier(.3,1.3,.5,1),top .35s cubic-bezier(.3,1.3,.5,1)!important}}
.f5blk:focus-visible{{outline:3px solid #002FA7;outline-offset:3px}}
.f3fold{{left:calc(-1*var(--mx,0px) - 4px);width:calc(1928px + 2*var(--mx,0px));pointer-events:none}}
.bsh{{position:absolute;left:0;top:0;width:100%;height:100%;transition:transform .45s cubic-bezier(.3,.8,.3,1)}}
.bsh .pn{{position:absolute;right:30px;bottom:18px;font:13px/1 "Helvetica Neue",Helvetica,Arial,sans-serif;color:#999}}
.docB.out .bsh:first-child{{}}
.f3doc{{cursor:pointer;outline:none}}
.f3doc .lift{{position:absolute;inset:0;transition:transform .3s cubic-bezier(.3,1.5,.5,1)}}
.f3doc:not(.out):hover .lift,.f3doc:not(.out):focus-visible .lift{{transform:translateY(-16px)}}
.f3doc.out{{cursor:pointer;filter:drop-shadow(0 14px 24px rgba(0,20,90,.28))}}
.f3doc img{{position:absolute;inset:0;width:100%;height:100%;display:block;pointer-events:none;user-select:none}}
.f3doc .txt{{position:absolute;inset:0;overflow:hidden;user-select:none}}
.docA .txt{{padding:22px 30px;color:#fff;font:15px/1.5 "Helvetica Neue",Helvetica,Arial,sans-serif}}
.docA.pg2 .txt{{padding:20px 30px;font-size:14.6px;line-height:1.4}}
.docA h3{{margin:0 0 12px;font-size:20px;font-weight:700}}
.docA h4{{margin:12px 0 2px;font-size:16px;font-weight:700}}
.docA.pg2 h4:first-child{{margin-top:0}}
.docA p{{margin:0}}
.docB .txt{{position:absolute;inset:0;padding:24px 34px;color:#6d6d6d;font:15.5px/1.45 "Helvetica Neue",Helvetica,Arial,sans-serif}}
.docB h3{{margin:0 0 10px;font-size:14px;font-weight:500;color:#888;letter-spacing:.02em}}
.docB h4{{margin:0 0 10px;font-size:19px;font-weight:500;color:#555}}
.docB p{{margin:0 0 9px}}
.docB p.note{{font-style:italic;color:#8a8a8a}}
.f3dim{{background:none;opacity:0;pointer-events:none}}
.f3dim.on{{opacity:1;pointer-events:auto;cursor:zoom-out}}
.house3d{{cursor:grab;touch-action:none}}
.house3d:active{{cursor:grabbing}}
.house3d canvas{{width:100%;height:100%;display:block}}
.house3d .hl{{position:absolute;left:50%;top:50%;translate:-50% -50%;font:500 20px/1 "Helvetica Neue",Helvetica,Arial,sans-serif;color:#002fa7;pointer-events:none}}
.screen{{background:#0b1340;overflow:hidden}}
.screen video{{width:100%;height:100%;display:block;object-fit:cover;background:#0b1340}}
.dscreen{{background:#fff}}
.dscreen video{{background:#fff;object-fit:contain}}
.screen .play{{position:absolute;left:50%;bottom:64px;translate:-50% 0;width:260px;height:170px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px;background:none;border:0;cursor:pointer;
  font:500 26px/1 "Helvetica Neue",Helvetica,Arial,sans-serif;color:#002fa7;transition:transform .35s cubic-bezier(.3,1.6,.5,1)}}
.screen .play:hover,.screen .play:focus-visible{{transform:scale(1.08) rotate(-3deg)}}
.screen.playing .play{{display:none}}
.cap4{{display:flex;justify-content:space-between;align-items:baseline;font:500 24px/1.2 "Helvetica Neue",Helvetica,Arial,sans-serif;color:#002fa7}}
.cap4 b{{font-weight:700;letter-spacing:.02em}}
.cal3d{{cursor:grab;touch-action:none}}
.cal3d:active{{cursor:grabbing}}
.cal3d canvas{{width:100%;height:100%;display:block}}
.cal3d .hl{{position:absolute;left:50%;top:50%;translate:-50% -50%;font:500 20px/1 "Helvetica Neue",Helvetica,Arial,sans-serif;color:#002fa7;pointer-events:none}}
.ripples{{position:absolute;inset:0;pointer-events:none}}
.ripple{{position:absolute;border:3px solid rgba(255,255,255,.75);border-radius:50%;pointer-events:none}}
.g2pg{{overflow:hidden;background:#f3f3f3}}
.g2pr{{position:absolute;box-sizing:border-box;border:4px solid #fff;box-shadow:0 2px 6px rgba(0,0,60,.25);object-fit:cover;cursor:zoom-in;user-select:none;-webkit-user-drag:none;transition:transform .2s}}
.g2pr:hover{{transform:scale(1.03)}}
.g2ph{{position:absolute;inset:0;opacity:0;transition:opacity .45s .15s}}
.g2pg.photos .g2ph{{opacity:1}}
.g2lm{{position:absolute;inset:0;overflow:hidden;cursor:grab;touch-action:none;background:#555;transition:opacity .45s,visibility 0s}}
.g2lm:active{{cursor:grabbing}}
.g2pg.photos .g2lm{{opacity:0;visibility:hidden;transition:opacity .45s,visibility 0s .45s}}
.g2mc{{position:absolute;width:1354px;height:1085px;transition:transform .5s cubic-bezier(.5,0,.7,.4)}}
.g2pg.photos .g2mc{{transform:scale(2.6)}}
.g2mc>img{{position:absolute;left:0;top:0;width:100%;height:100%;max-width:none;pointer-events:none;user-select:none}}
.g2ref{{overflow:hidden}}
.g2rin{{position:absolute;left:0;top:0;width:100%;will-change:transform}}
.g2rtrack{{background:#d9d9d9;box-shadow:inset 1px 0 #fff}}
.g2rtrack i{{position:absolute;left:1px;right:0;top:0;background:#b8bfbf;box-shadow:inset -1px -1px #404040,inset 1px 1px #fff,inset -2px -2px #808080}}
.g2pin{{position:absolute;width:60px;height:70px;padding:0;border:0;background:none;cursor:pointer}}
.g2pin i{{position:absolute;left:14px;top:56px;width:32px;height:12px;border-radius:50%;border:3px solid #ea4335;opacity:0;animation:pinpulse 1.8s ease-out infinite}}
@keyframes pinpulse{{0%{{transform:scale(.4);opacity:.9}}100%{{transform:scale(2.2);opacity:0}}}}
.g2pin:hover{{filter:drop-shadow(0 0 6px #fff)}}
.g2addr{{font:11px/15px Tahoma,Verdana,sans-serif;color:#222;text-align:left;padding:0 5px;border:0;background:none;white-space:nowrap;overflow:hidden;cursor:default}}
.g2addr.back{{cursor:pointer;color:#002FA7}}
.g2addr.back:hover{{text-decoration:underline}}
.g2note{{user-select:none;-webkit-user-drag:none}}
.g2anim{{overflow:hidden;background:#fff;cursor:grab;touch-action:none;outline:none}}
.g2anim:active{{cursor:grabbing}}
.g2anim img{{position:absolute;left:0;top:0;width:100%;height:100%;object-fit:contain;pointer-events:none;user-select:none;visibility:hidden}}
.g2anim img.cur,.g2anim img.nb{{visibility:inherit}}
.g2thumb{{background:#d4d0c8;box-shadow:inset -1px -1px #404040,inset 1px 1px #fff,inset -2px -2px #808080,inset 2px 2px #dfdfdf;transition:top .3s ease}}
.filmwrap{{cursor:grab;touch-action:none}}
.filmwrap:active{{cursor:grabbing}}
.filmwrap img{{pointer-events:none;user-select:none;-webkit-user-drag:none}}
.sketch{{cursor:grab;touch-action:none;filter:drop-shadow(9px -9px 2.5px rgba(0,0,208,.5));transition:transform .25s cubic-bezier(.3,1.4,.5,1),filter .25s;user-select:none;-webkit-user-drag:none}}
.sketch.lift{{cursor:grabbing;transition:filter .2s;filter:drop-shadow(16px -14px 6px rgba(0,0,208,.45))}}
.g3wv{{object-fit:contain;background:#fff;pointer-events:none}}
.g3win{{cursor:pointer;filter:drop-shadow(8px -8px 3px rgba(20,20,200,.5));user-select:none;-webkit-user-drag:none}}
.vrball{{position:absolute;left:50%;top:50%;z-index:6;width:calc(860px*var(--s,1));height:calc(860px*var(--s,1));translate:-50% -50%;cursor:grab;touch-action:none;user-select:none;
  filter:drop-shadow(calc(10px*var(--s,1)) calc(-10px*var(--s,1)) calc(6px*var(--s,1)) rgba(0,0,208,.4));animation:vrfloat 7s ease-in-out infinite}}
.vrball.drag{{cursor:grabbing}}
.vrball>*{{position:absolute;inset:0;width:100%;height:100%;pointer-events:none}}
.vrball>img{{-webkit-user-drag:none}}
.vrball.gl>img{{visibility:hidden}}
.vrball>canvas.juan{{clip-path:circle(49%);opacity:0}}
.vrball>img.vrtrump,.vrball.gl>img.vrtrump{{visibility:inherit;inset:auto;left:50%;top:50%;width:80%;height:auto;opacity:0;mix-blend-mode:multiply;transform:translate(-50%,-50%);animation:trumpsway 3.2s ease-in-out infinite}}
@keyframes trumpsway{{0%,100%{{transform:translate(-51%,-49%) rotate(-1.5deg)}}50%{{transform:translate(-49%,-52%) rotate(1.5deg)}}}}
.vrball path{{fill:none;stroke:#002fa7;stroke-linecap:round;stroke-linejoin:round}}
.vrball .r1{{stroke-width:5}} .vrball .r2{{stroke-width:1.8;opacity:.75}}
@keyframes vrfloat{{0%,100%{{transform:translateY(0) rotate(-1deg)}}50%{{transform:translateY(calc(-10px*var(--s,1))) rotate(1deg)}}}}
.vrpapers{{position:absolute;left:50%;top:50%;width:calc(1920px*var(--s,1));height:calc(1080px*var(--s,1));translate:-50% -50%;z-index:7;pointer-events:none}}
.vrpapers>div{{position:absolute;left:0;top:0;width:1920px;height:1080px;transform:scale(var(--s,1));transform-origin:0 0}}
.vrp>.vrsheet{{position:absolute;inset:0;width:100%;height:100%;filter:drop-shadow(9px -9px 2.5px rgba(0,0,208,.5));user-select:none;-webkit-user-drag:none}}
.vrfig{{position:absolute;margin:0;display:flex;flex-direction:column;gap:10px}}
.vrfig img{{flex:1;min-height:0;width:100%;object-fit:cover;border:1.5px solid #002fa7;box-shadow:6px -6px 0 rgba(0,47,167,.18);mix-blend-mode:multiply;opacity:.92}}
.vrfig figcaption{{font:italic 400 19px/1.2 "EB Garamond",Garamond,Georgia,serif;color:#002fa7;text-align:center}}
.vrtext{{position:absolute;color:#1b1f3b;font:400 21px/1.42 "EB Garamond",Garamond,Georgia,serif;display:flex;flex-direction:column;justify-content:center;text-align:center}}
.vrtext h3{{margin:.2em 0 .45em;font:500 44px/1.04 "EB Garamond",Garamond,Georgia,serif;color:#002fa7;letter-spacing:-.01em}}
.vrtext p{{margin:0}}
.vrtext.em{{font-size:25px;line-height:1.4}}
.vrtext.em h3{{margin:.35em 0 .6em}}
.vrtext.em p+p{{margin-top:.9em}}
.vrtext .s{{font-size:19px;line-height:1.42;text-align:left}}
.vrtext .c{{font-style:italic;color:#002fa7;font-size:20px}}
.vrtext .tr{{font-size:24px;color:#002fa7;margin-top:-.3em}}
.vrtext .ar{{font:400 30px/1.3 "Amiri","Geeza Pro","Traditional Arabic","Times New Roman",serif;color:#002fa7;margin-top:.2em!important}}
.vrfig.fit{{justify-content:center;gap:16px}}
.vrfig.fit img{{flex:0 0 auto;height:auto}}
.vrtext .k{{font-size:17px;letter-spacing:.14em;text-transform:uppercase;color:#002fa7}}
.vrtext .d{{font-style:italic;margin-bottom:1.1em}}
.vrtext .n b{{font-weight:500;color:#c4122f;letter-spacing:.06em}}
.vrp{{position:absolute;opacity:0}}
.vrblob{{position:absolute;left:0;top:0;width:1920px;height:1080px;pointer-events:none;visibility:hidden;opacity:.93;
  background:url(vr/wk3.webp) center/cover no-repeat,#5a0b14;filter:drop-shadow(0 0 0 transparent)}}
.vrscreen{{position:absolute;left:379px;top:161px;width:1123px;height:766px;display:flex;flex-direction:column;box-sizing:border-box;padding:24px 26px 0;opacity:0;visibility:hidden;transition:opacity .6s;pointer-events:auto;z-index:2}}
.vrscreen.on{{opacity:1;visibility:inherit}}
.vrplay{{flex:0 0 auto;display:flex}}
.vrplay video{{width:100%;aspect-ratio:16/9;display:block;object-fit:contain;background:#1b1712;border-radius:6px;box-shadow:0 6px 18px rgba(40,25,10,.28)}}
.vrlist{{list-style:none;margin:12px 0 0;padding:12px 4px 0;display:flex;gap:40px;flex:1;min-height:0;border-top:1.5px solid rgba(0,47,167,.35)}}
.vrlist li{{cursor:pointer;flex:1;min-width:0;font:500 28px/1.1 "EB Garamond",Garamond,Georgia,serif;color:#2a2620;opacity:.55;transition:opacity .25s}}
.vrlist[hidden]{{display:none}}
.vrlist li:hover,.vrlist li.on{{opacity:1}}
.vrlist li.on{{color:#00237d}}
.vrlist b{{display:inline-block;font:700 14px/1 "EB Garamond",Garamond,Georgia,serif;letter-spacing:.16em;color:#00237d;margin-right:10px;vertical-align:3px}}
.vrlist i{{display:block;margin-top:3px;font:italic 400 18px/1.2 "EB Garamond",Garamond,Georgia,serif;color:#4a4436;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}
.vrtray{{position:absolute;visibility:hidden;pointer-events:none;user-select:none;-webkit-user-drag:none;transform-origin:50% 50%;
  filter:drop-shadow(14px -12px 6px rgba(0,0,208,.42)) drop-shadow(0 30px 40px rgba(20,10,40,.25))}}
.vrcup{{position:absolute;opacity:0;user-select:none;-webkit-user-drag:none;pointer-events:auto;cursor:pointer;transform-origin:50% 60%;filter:drop-shadow(10px -10px 4px rgba(0,0,208,.45))}}
.vrsplash{{position:absolute;left:0;top:0;width:385px;height:517px;visibility:hidden;pointer-events:none;transform-origin:35% 100%;filter:drop-shadow(0 3px 4px rgba(80,0,20,.25))}}
.vrdrop{{position:absolute;left:0;top:0;width:26px;height:34px;margin:-17px 0 0 -13px;visibility:hidden;pointer-events:none;
  background:radial-gradient(circle at 38% 35%,#ff8a9a 0 9%,#a3102a 32%,#4a0010 78%);border-radius:50% 50% 50% 50%/62% 62% 40% 40%;filter:drop-shadow(0 2px 2px rgba(60,0,10,.35))}}
.vrvid{{position:absolute;left:560px;top:315px;width:800px;height:450px;border-radius:30px;overflow:hidden;opacity:0;visibility:hidden;pointer-events:auto;
  background:#2a0710;box-shadow:0 0 0 2px rgba(255,220,200,.25),0 20px 60px rgba(40,0,10,.45);transition:opacity .5s,transform .5s cubic-bezier(.2,.9,.3,1.1);transform:scale(.9)}}
.vrvid.on{{opacity:1;visibility:inherit;transform:none}}
.vrvid video{{width:100%;height:100%;object-fit:cover;display:block;background:#2a0710}}
.vrvph{{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px;color:#f6dfd6;text-align:center;pointer-events:none;
  font:italic 400 22px/1.3 "EB Garamond",Garamond,Georgia,serif}}
.vrvph b{{font:700 15px/1 "EB Garamond",Garamond,Georgia,serif;font-style:normal;letter-spacing:.16em;text-transform:uppercase;color:#ffb8c2}}
.vrvid.has .vrvph{{display:none}}
.vrvid:not(.has) video{{display:none}}
.vrball>.vrwrap{{display:contents}}
.vrwrap>.vrw{{position:absolute;inset:auto;opacity:0}}
.vrwrap>.vrw img{{display:block;width:100%;height:100%;-webkit-user-drag:none}}
.vrwrap>.vrw.full{{mix-blend-mode:multiply}}
.vrcup.tip{{pointer-events:none}}
.vrreel{{position:absolute;display:none;opacity:.7;pointer-events:none;user-select:none;-webkit-user-drag:none;transform-origin:50% 50.15%}}
.vrstrip{{position:absolute;inset:0;width:100%;height:100%;z-index:9;pointer-events:none}}
.vrplatter{{position:absolute;left:-228px;top:-529px;width:1650px;height:2169px;visibility:hidden;pointer-events:none;transform-origin:50% 50%;will-change:transform}}          /* VR 7: the platter, laid on its side as in the drawing; three layers so the paper and the lace can come off later */
.vrplatter>img{{position:absolute;user-select:none;-webkit-user-drag:none}}
.vrplatter>.pl-tray{{left:0;top:0;width:1650px;height:2169px;filter:drop-shadow(-13px -13px 7px rgba(0,30,190,.3)) drop-shadow(0 22px 34px rgba(20,10,40,.2))}}   /* shadow on the still tray only: a filter over the playing video would be redone every frame */
.vrplatter>.pl-dome{{position:absolute;left:350px;top:345px;width:960px;height:1505px;opacity:0;visibility:hidden}}   /* the picture that comes up on the bare silver */
.pl-dome>.pl-up2{{position:absolute;left:50%;top:50%;width:1240px;height:629px;transform:translate(-50%,-50%) rotate(-90deg);background:url(vr/dome.webp) 0 0/100% 100%;
  -webkit-mask:linear-gradient(90deg,transparent,#000 5%,#000 95%,transparent),linear-gradient(180deg,transparent,#000 7%,#000 93%,transparent);-webkit-mask-composite:source-in;
  mask:linear-gradient(90deg,transparent,#000 5%,#000 95%,transparent),linear-gradient(180deg,transparent,#000 7%,#000 93%,transparent);mask-composite:intersect}}   /* whole picture, edges melting into the silver */
.vrplatter>.pl-lace{{left:137px;top:206px;width:1322px;height:1749px;filter:drop-shadow(-9px -9px 5px rgba(0,30,190,.26))}}
.vrplatter{{perspective:4200px}}
.vrplatter>.pl-card{{position:absolute;left:300px;top:315px;width:1048px;height:1547px;transform-style:preserve-3d;pointer-events:auto}}   /* the card turns over like a photograph: shot on the front, sound devlog on the back */
.pl-card>.pl-face{{position:absolute;inset:0;backface-visibility:hidden;-webkit-backface-visibility:hidden}}
.pl-card>.pl-face.back{{transform:rotateY(180deg)}}
.pl-card.c2{{transform:rotate(1.4deg) translate(6px,-4px)}}        /* a second card lying under the first, a little askew */
.pl-up{{position:absolute;left:50%;top:50%;width:1547px;height:1048px;transform:translate(-50%,-50%) rotate(-90deg);box-sizing:border-box;padding:34px 36px 0;
  display:flex;flex-direction:column;background:#efe6d6 url(vr/cream.webp) 0 0/100% 100%;box-shadow:16px -16px 8px rgba(0,30,190,.3),0 10px 26px rgba(40,25,10,.18)}}   /* the same cream card as on the VR 4 tray, upright */
.pl-up>video{{display:block;width:100%;aspect-ratio:16/9;background:#1b1712;border-radius:9px;box-shadow:0 6px 18px rgba(40,25,10,.28)}}
.pl-up>.pl-label{{flex:1;display:flex;align-items:center;justify-content:space-between;gap:30px;margin-top:20px;border-top:2px solid rgba(0,47,167,.35);padding:0 6px}}
.pl-label span{{font:500 50px/1.1 "EB Garamond",Garamond,Georgia,serif;color:#00237d}}
.pl-label b{{font-weight:700;font-size:26px;letter-spacing:.18em;margin-right:16px;vertical-align:7px}}
.pl-label i{{font-size:34px;color:#4a4436;margin-left:22px}}
.pl-label em{{font:italic 400 28px/1 "EB Garamond",Garamond,Georgia,serif;color:#7a705c}}
.g4app{{appearance:none;border:0;background:none;padding:0;margin:0;cursor:pointer;display:flex;flex-direction:column;align-items:center;gap:8px}}   /* game 4: desktop icons, XP style */
.g4app img{{width:175px;height:auto;display:block;pointer-events:none;transition:transform .2s}}
.g4app:hover img{{transform:translateY(-4px)}}
.g4app span{{font:400 26px/1.15 Tahoma,Verdana,"Segoe UI",sans-serif;color:#fff;padding:1px 8px;text-shadow:1px 1px 0 #000,-1px 1px 0 rgba(0,0,0,.6),1px -1px 0 rgba(0,0,0,.6),0 0 4px rgba(0,0,0,.9),0 0 8px rgba(0,0,0,.5)}}
.g4app.sel span{{background:#316ac5;text-shadow:none}}
.g4app:focus-visible span{{outline:2px dotted #fff;outline-offset:2px}}
.g4w{{opacity:0;transform:scale(.06);transition:transform .32s cubic-bezier(.2,.8,.25,1),opacity .22s;pointer-events:none}}   /* closed: tucked into its icon */
.g4w.open{{opacity:1;transform:none;pointer-events:auto}}
.g4w>img{{position:absolute;left:0;top:0;width:740px;height:846px;pointer-events:none}}
.g4body{{position:absolute;left:5px;top:58px;width:730px;height:781px;background:#f4f4f4;display:flex;align-items:center;justify-content:center}}
.g4ph{{margin:0;font:400 28px/1.3 Tahoma,Verdana,sans-serif;color:#b9b9c4}}
.g4c{{display:none;position:absolute;inset:0;padding:18px 20px 20px;box-sizing:border-box;flex-direction:column;gap:12px;font-family:Tahoma,Verdana,sans-serif;color:#1d2340;text-align:left}}
.g4c.on{{display:flex}}
.g4hd{{display:flex;align-items:baseline;gap:12px;border-bottom:2px solid #002FA7;padding-bottom:7px}}
.g4hd b{{font:700 26px/1 Tahoma,Verdana,sans-serif;color:#002FA7}}
.g4hd span{{font-size:16px;color:#6a7090}}
.g4hero{{width:100%;height:auto;display:block;margin:2px 0 -4px}}
.g4txt h3{{margin:0 0 6px;font:700 21px/1.2 Tahoma,Verdana,sans-serif;color:#002FA7}}
.g4txt p{{margin:0 0 8px;font-size:16.5px;line-height:1.5}}
.g4tags{{display:flex;gap:8px;margin-top:10px!important}}
.g4tags span{{font-size:13.5px;padding:3px 10px;border:1px solid #9aa6d6;background:#e8ecfa;color:#002FA7;border-radius:3px}}
.g4c figure{{margin:0;min-width:0}}
.g4c figcaption{{font-size:13.5px;color:#4a5175;margin-top:5px}}
.g4vid video{{width:100%;aspect-ratio:16/9;display:block;background:#2b2b2b;border:1px solid #8c93b4;box-sizing:border-box}}
.g4row{{display:flex;gap:12px;align-items:flex-start}}
.g4row img{{width:100%;height:auto;display:block;border:1px solid #8c93b4;box-sizing:border-box}}
.g4bar{{position:absolute;left:0;right:0;bottom:0;height:calc(var(--sg,.5)*72px);z-index:40;pointer-events:none;background:url(game1/g4tb_l.webp) left top/auto 100% no-repeat,url(game1/g4tb_r.webp) right top/auto 100% no-repeat,url(game1/g4tb_m.webp) left top/auto 100% repeat-x;z-index:6}}
.vrcut{{position:absolute;visibility:hidden;opacity:0;user-select:none;-webkit-user-drag:none;pointer-events:none;transform-origin:50% 50%;z-index:9;filter:drop-shadow(10px -10px 4px rgba(0,0,208,.45))}}
.vrplate{{position:absolute;opacity:0;user-select:none;-webkit-user-drag:none;filter:drop-shadow(10px -10px 4px rgba(0,0,208,.5));animation:vrspin 120s linear infinite}}
@keyframes vrspin{{to{{rotate:360deg}}}}
.vrplate{{animation:none;pointer-events:auto;cursor:pointer;overflow:visible}}
.vrplate .flip{{position:absolute;inset:0;will-change:transform}}
.vrplate img{{position:absolute;inset:0;width:100%;height:100%;user-select:none;-webkit-user-drag:none}}
.vrplate .ptext{{position:absolute;left:289px;top:254px;width:364px;height:400px;display:flex;flex-direction:column;justify-content:center;text-align:center;
  font:500 21.5px/1.42 "EB Garamond",Garamond,Georgia,serif;color:#0b0d1f;user-select:text;-webkit-font-smoothing:antialiased}}
.vrplate .ptext h4{{margin:0 0 .55em;font:700 16px/1.25 "EB Garamond",Garamond,Georgia,serif;letter-spacing:.14em;text-transform:uppercase;color:#00237d}}
.vrplate .ptext p{{margin:0}}
.vrplate .ptext q{{color:#00237d;font-style:italic;font-weight:600}}
.vrplate .pnum{{position:absolute;left:289px;width:364px;top:676px;text-align:center;font:italic 600 17px/1 "EB Garamond",Garamond,Georgia,serif;color:#00237d}}
.kal{{position:absolute;left:0;top:0;z-index:5;pointer-events:none}}
.vra{{transition:none!important;user-select:none;-webkit-user-drag:none}}
.g3panel{{overflow:hidden;z-index:4;cursor:grab;touch-action:none;user-select:none}}
.g3panel.drag{{cursor:grabbing}}
.g3scroll{{position:absolute;left:0;top:0;width:100%;will-change:transform}}
.g3ph{{position:absolute;cursor:zoom-in}}
.g3ph img{{width:100%;height:100%;display:block;object-fit:cover;pointer-events:none;user-select:none}}
.g3panel.drag .g3ph{{cursor:grabbing}}
.g3bar{{position:absolute;right:4px;top:6px;bottom:6px;width:5px;border-radius:3px;background:rgba(0,47,167,.12)}}
.g3bar i{{position:absolute;left:0;right:0;border-radius:3px;background:#002fa7;opacity:.55}}
#cat{{cursor:pointer;transition:scale .2s}}
#cat:hover:not(.busy){{scale:1.03}}
#house,#plan{{transition:none;will-change:transform}}
.bang{{position:absolute;pointer-events:none;z-index:70;overflow:visible;mix-blend-mode:multiply}}
#fly{{cursor:pointer;transition:none;will-change:transform}}
#fly:hover:not(.busy){{animation:buzz .12s linear infinite}}
@keyframes buzz{{0%{{translate:0 0}}25%{{translate:1px -1px}}50%{{translate:-1px 1px}}75%{{translate:1px 1px}}}}
.bub:focus-visible{{outline:3px dashed #0000d0;outline-offset:-10px;border-radius:40%}}
.up{{transform:translateY(-10px) rotate(-2deg)}}
.vh{{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}}
@media (prefers-reduced-motion:reduce){{.ly{{transition:none}}}}
</style>
</head>
<body>
<h1 class="vh">Junhao Liang · CVA Portfolio · Bartlett, UCL</h1>
<div id="fit"><div id="art">
{chr(10).join(items)}
</div></div>
<section class="pg" id="pg-film" aria-label="Film">
<div class="art2">
{chr(10).join(EXT)}
<img class="ly" src="layers/grid.webp" alt="" style="left:0;top:0;width:1920px;height:1080px">
{WALLS_HTML}
{BOARD_HTML}
{FILM2_HTML}
<svg class="ly f3 dream bub" data-w="44" data-h="44" data-r="22" viewBox="-14 -14 72 72" style="left:324px;top:824px;width:72px;height:72px;overflow:visible;visibility:hidden" aria-hidden="true"><path class="clip" fill="#fff"/><path class="ink" fill="none" stroke="#2225cb" stroke-width="2.6" stroke-linejoin="round"/></svg>
<svg class="ly f3 dream bub" data-w="68" data-h="68" data-r="34" viewBox="-14 -14 96 96" style="left:422px;top:767px;width:96px;height:96px;overflow:visible;visibility:hidden" aria-hidden="true"><path class="clip" fill="#fff"/><path class="ink" fill="none" stroke="#2225cb" stroke-width="2.6" stroke-linejoin="round"/></svg>
<svg class="ly f3 dream bub" data-w="104" data-h="104" data-r="52" viewBox="-14 -14 132 132" style="left:564px;top:704px;width:132px;height:132px;overflow:visible;visibility:hidden" aria-hidden="true"><path class="clip" fill="#fff"/><path class="ink" fill="none" stroke="#2225cb" stroke-width="2.6" stroke-linejoin="round"/></svg>
<svg class="ly f3 dream big" data-w="1130" data-h="950" data-r="38" viewBox="-14 -14 1158 978" style="left:716px;top:51px;width:1158px;height:978px;overflow:visible;visibility:hidden" aria-hidden="true"><path class="clip" fill="#fff"/><path class="ink" fill="none" stroke="#2225cb" stroke-width="2.8" stroke-linejoin="round"/></svg>
<div class="ly f3 dreambox" role="region" aria-label="What the octopus imagines: click the upper half for the previous page, the lower half for the next" style="left:770px;top:105px;width:1022px;height:842px;visibility:hidden;transition:none"><div class="dpage on" data-i="0"><div class="dimg n1"><img src="film3/full1.webp" alt="" draggable="false"></div><div class="dcap"><b>01</b><span>Sketching the rooms</span><i>Hand-drawn plans of the house, reworked room by room.</i></div></div><div class="dpage" data-i="1"><div class="dimg n1"><img src="film3/full2.webp" alt="" draggable="false"></div><div class="dcap"><b>02</b><span>Function areas</span><i>Work, public and private space, original and renovated.</i></div></div><div class="dpage" data-i="2"><div class="dimg n1"><img src="film3/full3.webp" alt="" draggable="false"></div><div class="dcap"><b>03</b><span>Floors, before and after</span><i>Ground and second floor, with the walls taken out.</i></div></div><div class="dpage" data-i="3"><div class="dimg n2"><img src="film3/full4.webp" alt="" draggable="false"><img src="film3/full7.webp" alt="" draggable="false"></div><div class="dcap"><b>04</b><span>Inside the house</span><i>Two views of the rooms as they are today.</i></div></div><div class="dpage" data-i="4"><div class="dimg n2"><img src="film3/full5.webp" alt="" draggable="false"><img src="film3/full6.webp" alt="" draggable="false"></div><div class="dcap"><b>05</b><span>Plan studies</span><i>Smaller plan studies made along the way.</i></div></div><div class="dnum" aria-live="polite">1 / 5</div><div class="darr up" aria-hidden="true">&uarr;</div><div class="darr dn" aria-hidden="true">&darr;</div></div>
<img class="ly f3 octo3" src="layers/sticker-hi.png" alt="The octopus, arms up, holding the house over its head" draggable="false" style="left:46px;top:676px;width:400px;height:382px;visibility:hidden;transition:none">
<div class="ly f5n" aria-hidden="true" style="left:0;top:0;width:1px;height:1px;visibility:hidden"></div>   <!-- film 5: the first movable bookcase -->
{F5_HTML}
<div class="ly f5d screen dscreen" style="left:240px;top:96px;width:1440px;height:810px;visibility:hidden;transition:none">
<video id="draw-video" src="film5/drawing.mp4" poster="film5/drawing.jpg" preload="none" muted playsinline aria-label="Drawing the house: the floor plans redrawn by hand"></video>
</div>
<svg class="ly f5d frame4" data-w="1440" data-h="810" viewBox="-14 -14 1468 838" style="left:226px;top:82px;width:1468px;height:838px;overflow:visible;visibility:hidden;pointer-events:none" aria-hidden="true"><path class="ink" fill="none" stroke="#002fa7" stroke-width="4" stroke-linejoin="round"/><path class="clip" style="display:none"/></svg>
<div class="ly f5d cap4" style="left:240px;top:938px;width:1440px;visibility:hidden;transition:none"><b>Drawing the house</b><span>architectural drawings · redrawn by hand · 54 s</span></div>
<div class="ly f4 screen" style="left:240px;top:96px;width:1440px;height:810px;visibility:hidden;transition:none">
<video id="film-video" poster="film4/poster.jpg" preload="none" playsinline aria-label="Becoming, the final film"></video>
<button class="play" type="button" aria-label="Play Becoming"><svg viewBox="0 0 120 120" width="104" height="104"><circle cx="60" cy="60" r="56" fill="#fff" fill-opacity=".85"/><path d="M44 30 Q42 60 44 90 Q70 76 92 60 Q70 45 44 30Z" fill="#002fa7" stroke="#002fa7" stroke-width="6" stroke-linejoin="round"/></svg><span>play the film</span></button>
</div>
<svg class="ly f4 frame4" data-w="1440" data-h="810" viewBox="-14 -14 1468 838" style="left:226px;top:82px;width:1468px;height:838px;overflow:visible;visibility:hidden;pointer-events:none" aria-hidden="true"><path class="ink" fill="none" stroke="#002fa7" stroke-width="4" stroke-linejoin="round"/><path class="clip" style="display:none"/></svg>
<div class="ly f4 cap4" style="left:240px;top:938px;width:1440px;visibility:hidden;transition:none"><b>Becoming</b><span>final film · 3 min 20 s · group Mondrian</span></div>
<div class="ly f3 house3d" style="left:-110px;top:0px;width:740px;height:640px;visibility:hidden;transition:none"><canvas aria-label="3D model of the Schröder House, drag to turn it"></canvas><span class="hl">unfolding the house…</span></div>
<script type="application/json" id="script-data">{SCRIPT_JSON}</script>
<img id="octo-back" class="ly" src="film/octo-push.png" alt="" style="left:1334px;top:730px;width:288px;height:310px;visibility:hidden;transition:none">
<div class="sheet">
{FILM_HTML}
</div>
<img id="octo" class="ly" src="film/octo-push.png" alt="" style="left:1334px;top:730px;width:288px;height:310px;visibility:hidden;z-index:4;transition:none;clip-path:inset(-20px -20px -20px 28px)">
</div>
<a class="menu" href="#" aria-label="Menu, back to the calendar">menu</a>
</section>
<section class="pg" id="pg-game" aria-label="Game">
<div class="g4bar" aria-label="Taskbar"></div>
<div class="art2">
{chr(10).join(EXT)}
<img class="ly" src="layers/grid.webp" alt="" style="left:0;top:0;width:1920px;height:1080px">
{GAME_HTML}
<div class="ripples"></div>
{G2N_HTML}
{G3_HTML}
<div class="ly cal3d" style="left:0;top:0;width:1920px;height:1080px"><canvas aria-label="3D model of the November 6 tear-off calendar, drag to turn it"></canvas><span class="hl">tearing off the page…</span></div>
</div>
<a class="menu" href="#" aria-label="Menu, back to the calendar">menu</a>
</section>
<section class="pg" id="pg-vr" aria-label="Virtual reality">
<canvas class="vrstrip" aria-label="The storyboard on a strip of film, sliding from right to left over the ball"></canvas>
<canvas class="kal" aria-label="Rings of cats chasing rats chasing flies, growing outwards like a kaleidoscope"></canvas>
<div class="vrball" role="img" aria-label="VR project calendar page for 27 November 2026, Immersive Film and the Torrijos Ceiling, on a ball you can turn by dragging">
<img src="vr/ball.webp" alt="" draggable="false"><canvas></canvas><canvas class="juan" aria-label="3D model of Juan inside the ball, drag the ball to turn him"></canvas><img class="vrtrump" src="vr/trumpeters.webp" alt="Two medieval trumpeters blowing long golden trumpets hung with heraldic banners" draggable="false">
<div class="vrwrap"><div class="vrw key" data-op="0.82" aria-hidden="true" style="left:calc(-15.0px*var(--s,1));top:calc(373.8px*var(--s,1));width:calc(841.9px*var(--s,1));height:calc(479.8px*var(--s,1));mix-blend-mode:normal"><img src="vr/wk1.webp" alt="" draggable="false"></div><div class="vrw key" data-op="0.839" aria-hidden="true" style="left:calc(-199.6px*var(--s,1));top:calc(-288.9px*var(--s,1));width:calc(1267.3px*var(--s,1));height:calc(1165.3px*var(--s,1));mix-blend-mode:multiply"><img src="vr/wk2.webp" alt="" draggable="false"></div><div class="vrw key" data-op="0.929" aria-hidden="true" style="left:calc(-59.0px*var(--s,1));top:calc(-16.5px*var(--s,1));width:calc(947.4px*var(--s,1));height:calc(943.9px*var(--s,1));mix-blend-mode:multiply"><img src="vr/wk3.webp" alt="" draggable="false"></div></div>
<svg viewBox="0 0 860 860" aria-hidden="true"><path class="r1"/><path class="r2"/></svg></div>
<div class="vrpapers"><div><div class="vrplatter" role="img" aria-label="A silver rococo platter with a crochet lace doily and a cyanotype of birds in flight laid on it">
<img class="pl-tray" src="vr/platter.webp" alt="" draggable="false"><div class="pl-dome"><div class="pl-up2" role="img" aria-label="Is this the real life? Is this just fantasy? Caught in a dish pile, no escape from reality. Open your eyes, look up the dome and see. You are just a poor boy, Juan. Daydreamer Studio"></div></div><img class="pl-lace" src="vr/doily.webp" alt="" draggable="false"><div class="pl-card c2"><div class="pl-face"><div class="pl-up"><video src="vr/film.mp4" poster="vr/film.jpg" muted playsinline controls preload="none" aria-label="The finished film"></video>
<div class="pl-label"><span><b>03</b>The film<i>Final cut</i></span><em>&uarr; scroll back</em></div></div></div></div>
<div class="pl-card c1"><div class="pl-face"><div class="pl-up"><video src="vr/shot1.mp4" poster="vr/shot1.jpg" muted loop playsinline controls preload="none" aria-label="First rendered shot from the storyboard"></video>
<div class="pl-label"><span><b>01</b>First render<i>The storyboard, shot one</i></span><em>scroll to turn over &darr;</em></div></div></div>
<div class="pl-face back"><div class="pl-up"><video src="vr/audiolog.mp4" poster="vr/audiolog.jpg" muted loop playsinline controls preload="none" aria-label="Devlog: editing the sound"></video>
<div class="pl-label"><span><b>02</b>Devlog<i>Editing the sound</i></span><em>&uarr; scroll back</em></div></div></div></div></div><img class="vrreel" src="vr/reel1.webp" alt="" aria-hidden="true" draggable="false" style="left:442px;top:35px;width:1037px;height:1023px">
<img class="vrreel" src="vr/reel2.webp" alt="" aria-hidden="true" draggable="false" style="left:153px;top:-250px;width:1615px;height:1593px">
<img class="vrreel" src="vr/reel3.webp" alt="Rings of film with stills from the Juan film, unspooling round the ball" draggable="false" style="left:-324px;top:-720px;width:2569px;height:2533px">{VR2_HTML}
<div class="vrplate l" data-pages="script" style="left:-367px;top:66px;width:949px;height:949px" role="group" aria-label="The script, click the upper half for the previous act and the lower half for the next">
<div class="flip"><img src="vr/bigplate.webp" alt="Plate with a blue and gold floral border" draggable="false"><div class="ptext" aria-live="polite"></div><div class="pnum"></div></div>
<div class="flip" aria-hidden="true" style="visibility:hidden"><img src="vr/bigplate.webp" alt="" draggable="false"><div class="ptext"></div><div class="pnum"></div></div></div>
<div class="vrblob" aria-hidden="true"></div>
<div class="vrscreen" aria-label="Videos">

<div class="vrplay"><video playsinline controls muted preload="none"></video></div>
<ol class="vrlist" data-set="4"><li data-v="vr/graffiti.mp4" data-p="vr/graffiti.jpg"><b>01</b>Graffiti experiment<i>Wiping and drawing on a plate in UE5</i></li>
<li data-v="vr/devlog.mp4" data-p="vr/devlog.jpg"><b>02</b>Devlog<i>Recorded demo</i></li></ol>
<ol class="vrlist" data-set="5" hidden><li data-v="vr/mk_cat.mp4" data-p="vr/mk_cat.jpg"><b>01</b>Making the cat<i>Low-poly model in Blender</i></li>
<li data-v="vr/mk_rat.mp4" data-p="vr/mk_rat.jpg"><b>02</b>Making the rat<i>Low-poly model in Blender</i></li>
<li data-v="vr/mk_fly.mp4" data-p="vr/mk_fly.jpg"><b>03</b>Making the fly<i>Low-poly model in Blender</i></li></ol></div>
<img class="vrtray" src="vr/tray.webp" alt="Silver serving tray with a lace doily and a blank card" draggable="false" style="left:15px;top:-95px;width:1837px;height:1274px">
<img class="vrcup l" src="vr/cup_l.webp" alt="Gilded goblet of red wine, click to raise a toast" draggable="false" data-lip="430,240" data-v="0" style="left:-490px;top:-282px;width:1223px;height:1310px">
<img class="vrcup r" src="vr/cup_r.webp" alt="Gilded goblet of red wine, click to raise a toast" draggable="false" data-lip="1490,240" data-v="1" style="left:1182px;top:-282px;width:1223px;height:1310px">
<img class="vrsplash" src="vr/splash.webp" alt="" aria-hidden="true" draggable="false"><img class="vrcup tip r" src="vr/cup_r_tip.webp" alt="" aria-hidden="true" draggable="false" style="left:1067px;top:-378px;width:1292px;height:1040px">
<img class="vrcup tip l" src="vr/cup_l_tip.webp" alt="" aria-hidden="true" draggable="false" style="left:-439px;top:-378px;width:1292px;height:1040px">
<img class="vrcut l" src="vr/fork.webp" alt="Silver fork, click to go back" draggable="false" style="left:5px;top:226px;width:100px;height:749px;rotate:32deg">
<img class="vrcut l" src="vr/spoon.webp" alt="Silver spoon, click to go back" draggable="false" style="left:108px;top:236px;width:164px;height:749px;rotate:32deg">
<img class="vrcut r" src="vr/knife.webp" alt="Fish knife with an engraved blade" draggable="false" style="left:1702px;top:196px;width:87px;height:789px;rotate:-32deg">
<div class="vrdrop" aria-hidden="true"></div>
<div class="vrvid" role="dialog" aria-label="Video">
<video playsinline controls preload="none"></video>
<div class="vrvph"><b></b><span>Video coming soon</span></div></div>
<div class="vrplate r" data-pages="story" style="left:1339px;top:66px;width:949px;height:949px" role="group" aria-label="Story background, click the upper half for the previous page and the lower half for the next">
<div class="flip"><img src="vr/bigplate.webp" alt="Plate with a blue and gold floral border" draggable="false"><div class="ptext" aria-live="polite"></div><div class="pnum"></div></div>
<div class="flip" aria-hidden="true" style="visibility:hidden"><img src="vr/bigplate.webp" alt="" draggable="false"><div class="ptext"></div><div class="pnum"></div></div></div></div></div>
<div class="art2">
{chr(10).join(EXT)}
<img class="ly" src="layers/grid.webp" alt="" style="left:0;top:0;width:1920px;height:1080px">
</div>
<a class="menu" href="#" aria-label="Menu, back to the calendar">menu</a>
</section>
<div id="lb" role="dialog" aria-modal="true" aria-label="Enlarged image"><img alt=""><video muted playsinline preload="none" hidden></video><button class="x" type="button">close</button></div>
<script>
// reopening the page lands where you left it: the last section and the page inside it are remembered on this device
window.__keep={{get:k=>{{try{{return localStorage.getItem('jl:'+k)}}catch(e){{return null}}}}, set:(k,v)=>{{try{{localStorage.setItem('jl:'+k,v)}}catch(e){{}}}}}};
try{{ if(!location.hash){{const r=__keep.get('route'); if(r&&r!=='#') history.replaceState(null,'',r)}} else __keep.set('route',location.hash) }}catch(e){{}}
addEventListener('hashchange',()=>__keep.set('route',location.hash||'#'));
{{
const art=document.getElementById('art');
const fit=()=>{{const s=Math.min(innerWidth/1920,innerHeight/1080), sg=Math.min(innerWidth/1920,innerHeight/1152);   // game pages leave room for the taskbar along the bottom
  document.documentElement.style.setProperty('--s',s); document.documentElement.style.setProperty('--sg',sg);
  document.documentElement.style.setProperty('--mx',Math.max(0,(innerWidth/s-1920)/2)+'px'); document.documentElement.style.setProperty('--my',Math.max(0,(innerHeight/s-1080)/2)+'px');   // how far the art board falls short of the window edges
  [art,...document.querySelectorAll('.art2')].forEach(a=>{{ const g=!!a.closest('#pg-game'), k=g?sg:s; a.style.transform=`translate(-50%,-50%) scale(${{k}})`; a.style.top=g?`calc(50% - ${{36*sg}}px)`:'' }})}};
// pages: #film opens the film page (grid paper for now); peel.js plays the sticker transition between them
window.showPage=(id,snap)=>document.querySelectorAll('.pg').forEach(pg=>{{if(snap)pg.classList.add('snap');
  pg.classList.toggle('on',pg.id==='pg-'+id); if(snap){{pg.offsetWidth; pg.classList.remove('snap')}}}});
addEventListener('resize',fit);fit();
// VR 4: the two films on the card on the tray. The graffiti experiment first, then the devlog; click a title to switch.
(()=>{{
  const sc=document.querySelector('.vrscreen'); if(!sc) return;
  const lists=[...sc.querySelectorAll('.vrlist')], v=sc.querySelector('video'); let cur=-1, items=[];
  const use=n=>{{ lists.forEach(l=>l.hidden=l.dataset.set!==String(n)); items=[...sc.querySelectorAll(`.vrlist[data-set="${{n}}"] li`)] }};   // VR 4: graffiti + devlog; VR 5: the cat, the rat, the fly
  use(4);
  function pick(i,play){{ cur=i; items.forEach((li,k)=>li.classList.toggle('on',k===i));
    v.poster=items[i].dataset.p; v.src=items[i].dataset.v; if(play) v.play().catch(()=>{{}}) }}
  sc.querySelectorAll('.vrlist li').forEach(li=>li.addEventListener('click',e=>{{e.stopPropagation(); pick(items.indexOf(li),true)}}));
  v.addEventListener('ended',()=>{{ if(cur<items.length-1) pick(cur+1,true) }});
  window.__vrScreenSet=n=>{{ use(n); pick(0,true) }};
  window.__vrScreen=on=>{{ sc.classList.toggle('on',on); if(on) {{ use(4); pick(0,true) }} else {{ use(4); try{{v.pause()}}catch(e){{}} v.removeAttribute('src'); v.load() }} }};
}})();

// VR 4: a toast. Click a goblet: the two clink, a single drop leaps from the rim into the ball, the ball floods with wine
// and swells until it can hold a video (left goblet: the UE5 plate-wiping experiment; right goblet: the recorded demo).
(()=>{{
  const pg=document.getElementById('pg-vr'), ball=pg&&pg.querySelector('.vrball'), cups=pg?[...pg.querySelectorAll('.vrcup:not(.tip)')]:[]; if(!cups.length) return;
  const drop=pg.querySelector('.vrdrop'), splash=pg.querySelector('.vrsplash'), panel=pg.querySelector('.vrvid'), vid=panel.querySelector('video'), ph=panel.querySelector('.vrvph b');
  const VIDS=[{{src:'',title:'Experiment &middot; wiping a plate in UE5'}},{{src:'',title:'Demo &middot; recorded playthrough'}}];   // add the files here when they arrive
  let state='idle', ac=null, FAST=1;
  const keep=v=>{{ __keep.set('vr4s',v); return v }};   // remember how far the VR 4-6 sequence got, so a reload lands back there
  const ease=t=>t<.5?2*t*t:1-(-2*t+2)**2/2, wait=ms=>new Promise(r=>setTimeout(r,ms));
  const anim=(ms,f)=>new Promise(res=>{{ms*=FAST; const t0=performance.now(); (function k(now){{const t=Math.min(1,(now-t0)/ms); f(t); t<1?requestAnimationFrame(k):res()}})(t0)}});
  const set=(w,gr)=>{{window.__vrWine=w; window.__vrGrow=gr; window.__vrRender&&window.__vrRender()}};
  function ding(){{ try{{ ac=ac||new (window.AudioContext||window.webkitAudioContext)(); const t=ac.currentTime;
    [[2637,.18],[3951,.09],[5274,.05]].forEach(([f,v])=>{{const o=ac.createOscillator(), g=ac.createGain(); o.frequency.value=f; g.gain.setValueAtTime(v,t); g.gain.exponentialRampToValueAtTime(.0001,t+1.4);
      o.connect(g).connect(ac.destination); o.start(t); o.stop(t+1.5)}}) }}catch(e){{}} }}
  // the four beats of VR4.psd, joined up: 1 goblets at rest, 2 one tips towards the ball and pours,
  // 3 the wine lands in the bottom of the ball, 4 it surges up and fills it
  const TIP=40.8, PIV={{r:[238,668], l:[990,668]}}, LIP={{r:[1378,230], l:[542,230]}};   // from the PSD: tilt angle, pivot and lip of the tipped goblet
  const mirror=(el,on)=>{{const x=parseFloat(el.style.left), w=parseFloat(el.style.width); el.style.transformOrigin=`${{430-x}}px 50%`; el.dataset.m=on?-1:1}};
  const tf=(el,extra)=>{{el.style.transform=`scaleX(${{el.dataset.m||1}}) ${{extra||''}}`}};
  // click a goblet: the two clink together, then the ball fills through the three wine keyframes of vr.psd
  // (layers 2, 4, 5, with their own opacity and blend). Each one rises in from the bottom behind a soft edge
  // while the one before it fades away.
  const keys=[...ball.querySelectorAll('.vrw.key')];
  function show(el,rise,fade,now){{                               // rise 0..1: how far up it has come; fade 0..1: its strength
    const h=el.offsetHeight, edge=h*.35, y=(1-rise)*(h+edge), ang=Math.sin((now||0)/700)*7*rise*(1-rise)*4;   // the surface sloshes while it moves
    el.style.opacity=String(+el.dataset.op*fade);
    el.style.webkitMaskImage=el.style.maskImage=`linear-gradient(${{ang}}deg, #000 ${{(h-y).toFixed(1)}}px, transparent ${{(h-y+edge).toFixed(1)}}px)`;
    el.style.transform=`translateY(${{((1-rise)*h*.06).toFixed(1)}}px)`;                       // each layer settles up into place
  }}
  // after the ball is full the wine spills out round it into the drawn shape, leaving the ball itself clear in the middle
  const tray=pg.querySelector('.vrtray'), blob=pg.querySelector('.vrblob'), BLOB=[872.9, 889.8, 889.8, 801.4, 729.5, 721.8, 735.0, 735.0, 729.2, 709.0, 645.7, 540.0, 489.3, 470.1, 458.2, 451.6, 446.8, 442.2, 436.0, 435.7, 433.4, 427.2, 421.6, 410.2, 400.7, 388.0, 380.4, 376.9, 379.6, 386.6, 404.6, 439.2, 482.4, 514.8, 548.3, 581.3, 619.6, 662.1, 715.7, 757.3, 768.3, 779.0, 777.9, 738.9, 739.9, 758.8, 762.0, 761.0, 753.4, 727.0, 694.4, 719.7, 764.6, 794.8, 804.3, 804.2, 783.0, 708.0, 666.3, 648.2, 636.9, 619.4, 591.9, 558.2, 517.1, 477.6, 450.1, 433.5, 418.2, 410.9, 402.8, 398.3, 402.4, 409.4, 418.2, 433.3, 460.5, 492.0, 511.1, 526.9, 547.0, 564.8, 585.3, 605.1, 625.6, 648.8, 675.4, 702.2, 717.5, 790.7, 870.5, 904.6, 911.0, 907.4, 826.2, 842.3], BR=430*.58;
  function spread(e,now){{                                          // e 0..1 how far it has spread
    const N=BLOB.length, pts=[]; let rx=BR, ry=BR;
    for(let k=0;k<N;k++){{ const a=-Math.PI+2*Math.PI*k/N;
      const r=BR+(BLOB[k]-BR)*e + Math.sin(a*3+now/520)*14*e*(1-e)*4 + Math.sin(a*7-now/330)*6*e;
      const x=960+Math.cos(a)*r, y=540+Math.sin(a)*r; rx=Math.max(rx,Math.abs(x-960)); ry=Math.max(ry,Math.abs(y-540));
      pts.push(`${{k?'L':'M'}}${{x.toFixed(1)}} ${{y.toFixed(1)}}`) }}
    const hole=`M${{960+BR}} 540 A${{BR}} ${{BR}} 0 1 0 ${{960-BR}} 540 A${{BR}} ${{BR}} 0 1 0 ${{960+BR}} 540 Z`;
    blob.style.clipPath=`path(evenodd,'${{pts.join(' ')}} Z ${{hole}}')`;
    blob.style.backgroundSize=`${{(2*rx*947.4/860).toFixed(0)}}px ${{(2*ry*943.9/860).toFixed(0)}}px, auto`;
    blob.style.visibility=e>0?'inherit':'hidden';
  }}
  const clearKeys=()=>{{ spread(0,0); tray.style.visibility='hidden'; tray.style.transform=''; ball.style.opacity=''; keys.forEach(el=>{{ const im=el.querySelector('img'); if(im) im.style.transform='';el.style.opacity='0'; el.style.transform=''; el.style.clipPath=''; el.style.filter=''; el.style.maskImage=el.style.webkitMaskImage=''}}) }};
  let fillRaf=0;
  async function clink(){{
    await anim(380,t=>{{const k=Math.sin(t*Math.PI/2); cups.forEach(o=>{{const d=o.classList.contains('l')?1:-1; o.style.transform=`translateX(${{d*70*k}}px) rotate(${{d*10*k}}deg)`}})}});
    await anim(520,t=>{{const k=1-ease(t); cups.forEach(o=>{{const d=o.classList.contains('l')?1:-1; o.style.transform=`translateX(${{d*70*k}}px) rotate(${{d*(10*k+Math.sin(t*12)*3*(1-t))}}deg)`}})}});
  }}
  async function toast(i){{
    if(state!=='idle'||(window.__vr4||0)<.9) return; state='busy';
    await clink();
    ball.classList.add('wine');
    // only the full wine ball (layer 5). A stream pours in from above; the surface rises, rocks and ripples,
    // and once the stream stops it settles flat and the clip is dropped.
    const last=keys[keys.length-1]; last.style.opacity=last.dataset.op; last.style.transform=''; last.style.maskImage=last.style.webkitMaskImage='';
    const W=last.offsetWidth, H=last.offsetHeight, cx=(430+59)/947.4*W, cy=(430+16.5)/943.9*H, R=430/947.4*W;
    const pour=(L,amp,tilt,str,now)=>{{                  // L fill 0..1, amp ripple size, tilt slope, str stream 0..1 (1 = from the very top)
      const y0=cy+R-L*2*R, sx=cx+R*.18+Math.sin(now/230)*R*.015, sw=R*(.035+.03*str), pts=[], N=40;
      const surf=x=>y0+tilt*(x-cx)+amp*(Math.sin(x/R*5.2+now/260)+.55*Math.sin(x/R*11.3-now/170))
                     -(str>0?amp*2.2*Math.exp(-Math.pow((x-sx)/(R*.22),2)):0);               // it heaps up where the stream lands
      const xs=[]; for(let k=0;k<=N;k++) xs.push(k/N*W);
      xs.forEach(x=>{{ if(str>0&&x>sx-sw&&x<sx+sw) return; if(str>0&&x>=sx+sw&&!pts.inStream){{             // go up the stream and back down
          const top=cy-R-40+(1-str)*(y0-(cy-R-40)), wob=t=>Math.sin(t/90+now/120)*sw*.25;
          pts.push(`${{(sx-sw).toFixed(1)}}px ${{surf(sx-sw).toFixed(1)}}px`);
          for(let y=surf(sx)-4;y>top;y-=24) pts.push(`${{(sx-sw*.8+wob(y)).toFixed(1)}}px ${{y.toFixed(1)}}px`);
          pts.push(`${{(sx-sw*.6).toFixed(1)}}px ${{top.toFixed(1)}}px`,`${{(sx+sw*.6).toFixed(1)}}px ${{top.toFixed(1)}}px`);
          for(let y=top;y<surf(sx)-4;y+=24) pts.push(`${{(sx+sw*.8+wob(y)).toFixed(1)}}px ${{y.toFixed(1)}}px`);
          pts.push(`${{(sx+sw).toFixed(1)}}px ${{surf(sx+sw).toFixed(1)}}px`); pts.inStream=true }}
        pts.push(`${{x.toFixed(1)}}px ${{surf(x).toFixed(1)}}px`) }});
      pts.push(`${{W}}px ${{H+20}}px`,`0px ${{H+20}}px`);
      last.style.clipPath=`polygon(${{pts.join(',')}})`;
    }};
    const pic=last.querySelector('img'); pic.style.transformOrigin='51.6% 47.3%';
    {{ const rr=(last.offsetWidth*430/947.4-1).toFixed(1); last.style.webkitMaskImage=last.style.maskImage=`radial-gradient(circle ${{rr}}px at 51.6% 47.3%, #000 98%, transparent 100%)` }}   // keep the moving marbling inside the ball
    const swirl=(n,k)=>{{ pic.style.transform=`rotate(${{((Math.sin(n/1700)*9+Math.sin(n/640)*3)*k).toFixed(2)}}deg) scale(${{(1+.04*k).toFixed(4)}}) translate(${{(Math.sin(n/780)*7*k).toFixed(1)}}px,${{(Math.cos(n/1050)*6*k).toFixed(1)}}px)` }};   // the marbling turns and drifts
    // uneven slosh: several slow swings at unrelated speeds, so it never repeats; the wine starts pale and thin and deepens as it fills
    const ph=[Math.random()*6,Math.random()*6,Math.random()*6];
    const tilt=(n,k)=>(Math.sin(n/610+ph[0])*.11+Math.sin(n/377+ph[1])*.06+Math.sin(n/1430+ph[2])*.08)*k;
    const tint=d=>{{last.style.opacity=String(+last.dataset.op*(.68+.32*d)); last.style.filter=`saturate(${{(.8+.2*d).toFixed(3)}}) brightness(${{(1.2-.2*d).toFixed(3)}})`}};
    await anim(2800,t=>{{const n=performance.now(), L=.04+.96*(t<.5?2*t*t:1-Math.pow(-2*t+2,2)/2);
      const gust=.6+.4*Math.sin(n/290+ph[1])*Math.sin(n/830+ph[2]);                        // ripples come and go
      tint(Math.pow(t,1.4)); swirl(n,1); pour(L,R*.045*gust*(1-.35*t),tilt(n,1-.35*t),0,n)}});
    await anim(1400,t=>{{const d=Math.pow(1-t,2), n=performance.now(); swirl(n,d); pour(1,R*.03*d,tilt(n,.65*d),0,n)}});  // and it settles
    pic.style.transform='';
    last.style.clipPath=''; last.style.filter=''; last.style.opacity=last.dataset.op;
    state=keep('full');
  }}

  // second toast: the tray slides in from the left, knocks the wine ball aside, the ball shrinks and bounces round the
  // screen off the edges, never crossing the card on the tray
  const CARD={{x0:405,y0:185,x1:1476,y1:788}}, R0=430*.58;
  let bx=960, by=540, br=R0, vx=0, vy=0, loop=0, rot=0, spin=0;
  const SMALL=.2, SPEED=560;                                     // bouncing size (of the full ball) and speed
  const S=()=>parseFloat(getComputedStyle(ball).getPropertyValue('--s'))||1;
  const place=()=>{{const s=S(); ball.style.translate=`calc(-50% + ${{((bx-960)*s).toFixed(1)}}px) calc(-50% + ${{((by-540)*s).toFixed(1)}}px)`; ball.style.scale=String(br/430); ball.style.rotate=rot.toFixed(1)+'deg'}};
  function bounce(now){{
    loop=requestAnimationFrame(bounce); const dt=Math.min(.033,(now-(bounce.t||now))/1000); bounce.t=now; if(!dt) return;
    const s=S(), hw=pg.clientWidth/2/s, hh=pg.clientHeight/2/s;
    bx+=vx*dt; by+=vy*dt; let hitW=0;
    if(bx-br<960-hw){{bx=960-hw+br; vx=Math.abs(vx); hitW=1}} if(bx+br>960+hw){{bx=960+hw-br; vx=-Math.abs(vx); hitW=1}}
    if(by-br<540-hh){{by=540-hh+br; vy=Math.abs(vy); hitW=1}} if(by+br>540+hh){{by=540+hh-br; vy=-Math.abs(vy); hitW=1}}
    const cx=Math.max(CARD.x0,Math.min(bx,CARD.x1)), cy=Math.max(CARD.y0,Math.min(by,CARD.y1)), dx=bx-cx, dy=by-cy, d=Math.hypot(dx,dy);
    if(d<br){{ const nx=d?dx/d:0, ny=d?dy/d:-1, dot=vx*nx+vy*ny; if(dot<0){{vx-=2*dot*nx; vy-=2*dot*ny; hitW=1}} bx=cx+nx*br; by=cy+ny*br }}
    if(hitW){{ const a=Math.atan2(vy,vx)+(Math.random()-.5)*.5; vx=Math.cos(a)*SPEED; vy=Math.sin(a)*SPEED;   // each bounce goes off at a slightly different angle
      if(Math.abs(vx)<SPEED*.25) vx=Math.sign(vx||1)*SPEED*.25; if(Math.abs(vy)<SPEED*.25) vy=Math.sign(vy||1)*SPEED*.25;
      spin=(Math.random()<.5?-1:1)*(140+Math.random()*260) }}                                                      // and sets it spinning a new way
    rot+=spin*dt; spin*=Math.pow(.6,dt);
    place();
  }}
  async function serve(){{
    if(state!=='full') return; state='busy';
    await clink();
    tray.style.visibility='inherit'; bx=960; by=540; br=R0; let hit=-1;
    ball.style.zIndex='8';                                       // the ball rides over the tray and the goblets once it is knocked loose
    const T0=-1900;
    await anim(1300,(t)=>{{ const e=1-Math.pow(1-t,3), tx=T0*(1-e); tray.style.transform=`translateX(${{tx.toFixed(1)}}px) rotate(${{(-(1-e)*4).toFixed(2)}}deg)`;
      const edge=1852+tx;
      if(hit<0&&edge>=bx-br) hit=t;
      if(hit>=0){{ const k=Math.min(1,(t-hit)/.35); br=R0+(R0*SMALL-R0)*(1-Math.pow(1-k,2)); rot+=(1-k)*9; bx=Math.max(bx,edge+br); by=540-60*k; place() }} }});
    tray.style.transform='';
    window.__vrScreen&&window.__vrScreen(true);
    {{ const a=-.6-Math.random()*.3; vx=Math.cos(a)*SPEED; vy=Math.sin(a)*SPEED; spin=320 }} bounce.t=0; loop=requestAnimationFrame(bounce);
    state=keep('tray');
  }}
  async function unserve(){{                                       // tray -> full: the ball comes home, the tray slides away
    if(state!=='tray') return; state='busy'; window.__vrScreen&&window.__vrScreen(false); await clink();
    cancelAnimationFrame(loop); const x0=bx,y0=by,r0=br, q0=rot;
    await anim(1000,t=>{{ const e=ease(t); bx=x0+(960-x0)*e; by=y0+(540-y0)*e; br=r0+(R0-r0)*e; rot=q0-q0%360*e; place();
      tray.style.transform=`translateX(${{(-1900*e*e).toFixed(1)}}px)` }});
    tray.style.visibility='hidden'; tray.style.transform=''; ball.style.translate=''; ball.style.scale=String(.58); ball.style.zIndex=''; ball.style.rotate=''; rot=0;
    state=keep('full');
  }}
  async function close(){{                                         // full -> empty
    if(state!=='full') return; state='busy'; await clink(); const last=keys[keys.length-1];
    await anim(1600,t=>{{const H=last.offsetHeight, y=H*(1-ease(t)), n=performance.now(), W=last.offsetWidth, pts=[];
      for(let k=0;k<=30;k++){{const x=k/30*W; pts.push(`${{x.toFixed(1)}}px ${{(H-y+Math.sin(x/W*14+n/200)*8*(1-t)).toFixed(1)}}px`)}}
      pts.push(`${{W}}px ${{H+20}}px`,`0px ${{H+20}}px`); last.style.clipPath=`polygon(${{pts.join(',')}})`}});
    clearKeys(); ball.classList.remove('wine'); state=keep('idle');
  }}
  // VR 5: the goblets give way to the cutlery (fork and spoon left, knife right, at the goblets' slant); the animals come back
  // behind; the tray, the films and the bouncing ball stay
  const cuts=[...pg.querySelectorAll('.vrcut')]; let quiet=0;
  const swap=(e)=>{{ window.__vr5=e;
    cups.forEach(o=>{{const d=o.classList.contains('l')?-1:1; o.style.visibility=e<1?'inherit':'hidden'; o.style.opacity=String(1-e); o.style.transform=`translate(${{d*e*360}}px,${{-e*140}}px)`}});
    cuts.forEach(o=>{{const d=o.classList.contains('l')?-1:1; o.style.visibility=e>0?'inherit':'hidden'; o.style.opacity=String(e); o.style.transform=`translate(${{d*(1-e)*360}}px,${{-(1-e)*140}}px)`}}) }};
  async function toV5(){{ if(state!=='tray') return; state='busy'; window.__vrScreenSet&&window.__vrScreenSet(5); await anim(1100,t=>swap(ease(t))); state=keep('vr5'); quiet=performance.now() }}
  async function fromV5(){{ if(state!=='vr5') return; state='busy';
    window.__vrScreenSet&&window.__vrScreenSet(4); await anim(1100,t=>swap(1-ease(t))); cups.forEach(o=>{{o.style.visibility='';o.style.opacity='1';o.style.transform=''}}); state=keep('tray'); quiet=performance.now() }}
  // VR 6: the ball comes home and grows back to full size, then swallows the tray, the films and the cutlery in a whirl,
  // and is left blank (no wine, no Juan) for what comes next
  const scr=pg.querySelector('.vrscreen'), eat=[...cuts,tray,scr];
  const gulp=(p,lag)=>eat.forEach((o,i)=>{{                       // p 0..1 how far each thing has been drawn in; the cutlery goes first
    const q=Math.max(0,Math.min(1,(p-(i<cuts.length?0:lag))/(1-lag))), e=Math.pow(q,2.2);
    const cx=o.offsetLeft+o.offsetWidth/2, cy=o.offsetTop+o.offsetHeight/2, d=i<cuts.length?(o.classList.contains('l')?1:-1):1;
    o.style.transform=q>0?`translate(${{((960-cx)*e).toFixed(1)}}px,${{((540-cy)*e).toFixed(1)}}px) rotate(${{(d*(i<cuts.length?620:380)*e).toFixed(1)}}deg) scale(${{(1-e).toFixed(4)}})`:'';
    o.style.opacity=String(q>.8?(1-q)/.2:1) }});
  // VR 6.psd: three rings of film round the ball. They unspool out of it after the gulp and turn slowly, each the other way
  const reels=[...pg.querySelectorAll('.vrreel')], R6=R0*1.25; let reelK=0, reelRaf=0;
  function reelLoop(now){{ reelRaf=requestAnimationFrame(reelLoop); window.__vr6r=reelK; const z=window.__vr7||0;
    // the rings are drawn on the background canvas (see the kaleidoscope below): only what is on screen gets painted
    window.__reels=reels.map((o,i)=>{{ const g=Math.max(0,Math.min(1,(reelK-i*.22)/.56)), e=1-Math.pow(1-g,3);
      return {{img:o, x:parseFloat(o.style.left), y:parseFloat(o.style.top), w:parseFloat(o.style.width), h:parseFloat(o.style.height),
        sc:(.2+.8*e)*(1+(1.4+i*.5)*z*z), rot:((i%2?-1:1)*now/1000*(3.2-i*.7)+(1-e)*(i%2?90:-90))*Math.PI/180, op:g>0&&z<1?.7*Math.min(1,g*2)*(1-z):0}} }}) }}
  const reelsOff=()=>{{ cancelAnimationFrame(reelRaf); reelRaf=0; reelK=0; window.__vr6r=0; window.__reels=null }};
  async function toV6(){{ if(state!=='vr5') return; state='busy'; cancelAnimationFrame(loop);
    const x0=bx,y0=by,r0=br,q0=rot, last=keys[keys.length-1], op=+last.dataset.op;
    await anim(1100,t=>{{const e=ease(t); bx=x0+(960-x0)*e; by=y0+(540-y0)*e; br=r0+(R0-r0)*e; rot=q0-(q0%360)*e; place()}});   // home, full size
    cuts.forEach(o=>o.style.zIndex='7');                                          // so they vanish into the ball, not over it
    await anim(1700,t=>{{ gulp(t,.18); br=R0*(1+.07*Math.sin(Math.PI*Math.min(1,t*1.15))); place() }});
    eat.forEach(o=>o.style.visibility='hidden'); window.__vrScreen&&window.__vrScreen(false);
    await anim(900,t=>{{const e=ease(t); br=R0*(1+.05*Math.sin(t*Math.PI*2)*(1-t)); place();   // a little gulp, and the ball empties
      last.style.opacity=String(op*(1-e)); window.__vr6=e}});
    await anim(700,t=>{{br=R0+(R6-R0)*ease(t); place()}});   // VR 6: the blank ball swells a little
    if(!reelRaf) reelRaf=requestAnimationFrame(reelLoop); await anim(1600,t=>{{reelK=t}}); reelK=1;
    state=keep('vr6'); quiet=performance.now() }}
  async function fromV6(){{ if(state!=='vr6') return; state='busy'; const last=keys[keys.length-1], op=+last.dataset.op;
    await anim(900,t=>{{reelK=1-ease(t); br=R6+(R0-R6)*ease(t); place()}}); reelsOff();
    await anim(700,t=>{{const e=ease(t); last.style.opacity=String(op*e); window.__vr6=1-e}});
    window.__vrScreen&&window.__vrScreen(true); window.__vrScreenSet&&window.__vrScreenSet(5);
    eat.forEach(o=>o.style.visibility='inherit'); tray.style.visibility='inherit';
    await anim(1300,t=>{{ gulp(1-ease(t),.18); br=R0*(1+.07*Math.sin(Math.PI*t)); place() }});
    eat.forEach(o=>{{o.style.transform='';o.style.opacity=''}}); scr.style.visibility=''; cuts.forEach(o=>{{o.style.zIndex='';o.style.opacity='1'}});
    await anim(700,t=>{{const e=1-Math.pow(1-t,2); br=R0+(R0*SMALL-R0)*e; place()}});
    {{ const a=-.6-Math.random()*.3; vx=Math.cos(a)*SPEED; vy=Math.sin(a)*SPEED; spin=320 }} bounce.t=0; loop=requestAnimationFrame(bounce);
    state=keep('vr5'); quiet=performance.now() }}
  // VR 7: the ball shrinks; the animals, the rings of film and the strip all fly outwards and fade, leaving one blank ball
  const R7=R0*.62;
  async function toV7(){{ if(state!=='vr6') return; state='busy';
    const tr=ball.querySelector('.vrtrump');
    await anim(1600,t=>{{const e=ease(t); window.__vr7=e; br=R6+(R7-R6)*e; place(); tr.style.opacity=String(Math.max(0,e*1.6-.6))}}); state=keep('vr7'); quiet=performance.now() }}
  async function fromV7(){{ if(state!=='vr7') return; state='busy';
    const tr=ball.querySelector('.vrtrump');
    await anim(1400,t=>{{const e=1-ease(t); window.__vr7=e; br=R6+(R7-R6)*e; place(); tr.style.opacity=String(Math.max(0,e*1.6-.6))}}); window.__vr7=0; state=keep('vr6'); quiet=performance.now() }}
  // VR 7, click the ball: it rolls off to the right taking the spiral of animals with it, and the platter slides in from the left
  const platter=pg.querySelector('.vrplatter'), PLT='rotate(90deg) scale(.7)', BX7=1500;
  const plat=(e,d)=>{{ platter.style.visibility=e>0?'inherit':'hidden';
    platter.style.transform=`translateX(${{(-(1-e)*1900).toFixed(1)}}px) ${{PLT}} rotate(${{(d*(1-e)*-8).toFixed(2)}}deg)` }};
  async function toV7b(){{ if(state!=='vr7') return; state='busy'; const q0=Math.round(rot/360)*360;
    await anim(1500,t=>{{ const e=ease(t), p=1-Math.pow(1-Math.min(1,t*1.1),3); bx=960+(BX7-960)*e; rot=q0+360*e; place(); plat(p,1) }});
    state=keep('vr7b'); quiet=performance.now(); card.style.transform=''; showVid(0) }}
  async function fromV7b(){{ if(state!=='vr7b') return; state='busy'; showVid(-1);
    await anim(1300,t=>{{ const e=ease(t); bx=BX7+(960-BX7)*e; place(); plat(1-e,-1) }}); platter.style.visibility='hidden'; state=keep('vr7'); quiet=performance.now() }}
  // scrolling on in VR 7: the card on the platter lifts and turns over to the sound devlog on its back, and back again
  const card=platter.querySelector('.pl-card.c1'), card2=platter.querySelector('.pl-card.c2'), vids=[...card.querySelectorAll('video'),card2.querySelector('video')];
  const showVid=i=>vids.forEach((v,k)=>{{ if(k===i) v.play().catch(()=>{{}}); else try{{v.pause()}}catch(e){{}} }});
  async function flip(to){{ const from=to?0:180, dest=to?180:0; state='busy';
    await anim(1200,t=>{{ const e=ease(t), lift=Math.sin(Math.PI*t);
      card.style.transform=`translateZ(${{(lift*420).toFixed(1)}}px) rotateY(${{(from+(dest-from)*e).toFixed(2)}}deg) rotateZ(${{(lift*(to?4:-4)).toFixed(2)}}deg)` }});
    showVid(to?1:0); state=keep(to?'vr7c':'vr7b'); quiet=performance.now() }}
  // and on: the last card is peeled off, then the lace, and the picture slowly comes up on the bare silver
  const lace=platter.querySelector('.pl-lace'), dome=platter.querySelector('.pl-dome'), C2='rotate(1.4deg) translate(6px,-4px)';
  async function bare(on){{ state='busy';
    if(on){{ showVid(-1);
      await anim(1000,t=>{{ const e=ease(t), l=Math.sin(Math.PI*Math.min(1,t*1.4)); card2.style.transform=`translateZ(${{(l*160).toFixed(1)}}px) translate(${{(-e*1500).toFixed(1)}}px,${{(e*1700).toFixed(1)}}px) rotate(${{(1.4-e*14).toFixed(2)}}deg)` }});
      card2.style.visibility='hidden';
      await anim(1000,t=>{{ const e=ease(t); lace.style.transform=`translate(${{(e*500).toFixed(1)}}px,${{(-e*2000).toFixed(1)}}px) rotate(${{(e*10).toFixed(2)}}deg)`; lace.style.opacity=String(1-e*.3) }});
      lace.style.visibility='hidden'; state=keep('vr7e') }}
    else {{
      lace.style.visibility='';
      await anim(900,t=>{{ const e=1-ease(t); lace.style.transform=`translate(${{(e*500).toFixed(1)}}px,${{(-e*2000).toFixed(1)}}px) rotate(${{(e*10).toFixed(2)}}deg)`; lace.style.opacity=String(1-e*.3) }});
      lace.style.transform=''; lace.style.opacity=''; card2.style.visibility='';
      await anim(900,t=>{{ const e=1-ease(t); card2.style.transform=`translate(${{(-e*1500).toFixed(1)}}px,${{(e*1700).toFixed(1)}}px) rotate(${{(1.4-e*14).toFixed(2)}}deg)` }});
      card2.style.transform=''; showVid(2); state=keep('vr7d') }}
    quiet=performance.now() }}
  const tr=ball.querySelector('.vrtrump'), R8=R6*1.4;
  async function swallow(on){{ state='busy';
    const bell=[BX7,540], pc=[597,555], d=[bell[0]-pc[0],bell[1]-pc[1]];   // into the middle of the ball   // the mouth of the upper trumpet, the platter's centre
    // the path drawn by hand: down and to the right under the ball, up its right side, over the top, and in at its left;
    // the platter keeps its long side along the line, shrinking as it goes, and is drawn into the ball
    const PATH=(()=>{{ const P=[pc].concat([[632,762],[804,900],[968,1042],[1321,1048],[1622,1038],[1838,909],[1958,693],[1941,487],[1838,366],[1648,271],[1476,278],[1338,332],[1312,435],[1325,530],[1377,607]]).concat([[BX7,540]]), out=[];
      for(let i=0;i<P.length-1;i++){{ const p0=P[Math.max(0,i-1)], p1=P[i], p2=P[i+1], p3=P[Math.min(P.length-1,i+2)];   // Catmull-Rom through the points
        for(let k=0;k<20;k++){{ const t=k/20, t2=t*t, t3=t2*t;
          out.push([.5*(2*p1[0]+(-p0[0]+p2[0])*t+(2*p0[0]-5*p1[0]+4*p2[0]-p3[0])*t2+(-p0[0]+3*p1[0]-3*p2[0]+p3[0])*t3),
                    .5*(2*p1[1]+(-p0[1]+p2[1])*t+(2*p0[1]-5*p1[1]+4*p2[1]-p3[1])*t2+(-p0[1]+3*p1[1]-3*p2[1]+p3[1])*t3)]) }} }}
      out.push(P[P.length-1]); const L=[0], A=[0]; for(let i=1;i<out.length;i++){{ L.push(L[i-1]+Math.hypot(out[i][0]-out[i-1][0],out[i][1]-out[i-1][1]));
        let a=Math.atan2(out[i][1]-out[i-1][1],out[i][0]-out[i-1][0]); if(i>1){{ while(a-A[i-1]>Math.PI) a-=2*Math.PI; while(a-A[i-1]<-Math.PI) a+=2*Math.PI }} A.push(a) }}   // heading, unwound
      A[0]=A[1]; return {{pts:out,L,A,len:L[L.length-1]}} }})();
    const along=u=>{{ const want=u*PATH.len, L=PATH.L; let i=1; while(i<L.length-1&&L[i]<want) i++;
      const f=(want-L[i-1])/Math.max(1e-6,L[i]-L[i-1]), a=PATH.pts[i-1], b=PATH.pts[i];
      return [a[0]+(b[0]-a[0])*f, a[1]+(b[1]-a[1])*f, PATH.A[i-1]+(PATH.A[i]-PATH.A[i-1])*f] }};
    const sw=e=>{{ platter.style.visibility=e<1?'inherit':'hidden';
      const [x,y,ang]=along(e), rot=ang*Math.min(1,e/.08);                          // the long side turns onto the line in the first moment, then follows it
      const sc=.7*Math.pow(1-e,1.35)+.004, st=1+.35*e;                           // and is drawn a little thinner as it is pulled in
      platter.style.transform=`translate(${{(x-pc[0]).toFixed(1)}}px,${{(y-pc[1]).toFixed(1)}}px) rotate(${{(rot*57.2958).toFixed(2)}}deg) scale(${{(sc*st).toFixed(4)}},${{(sc/st).toFixed(4)}}) rotate(90deg)`;
      platter.style.opacity=String(e>.9?(1-e)/.1:1) }};
    let rh=null; const home=e=>{{ if(rh===null||e===0) rh=rot; const up=Math.round(rh/360)*360; rot=rh+(up-rh)*e; bx=BX7+(960-BX7)*e; br=R7+(R8-R7)*e; place(); tr.style.opacity=String(1-e) }};
    const bloom=e=>{{ window.__vrPaint=e }};
    if(on){{
      await anim(3200,t=>{{ sw(Math.pow(t,2.1)); if(t>.85){{ const p=(t-.85)/.15; tr.style.transform=`scale(${{(1+.08*Math.sin(Math.PI*p)).toFixed(3)}})` }} }}); tr.style.transform='';   // a gulp at the end
      await anim(1300,t=>home(ease(t)));
      await anim(1900,t=>bloom(1-Math.pow(1-t,3))); state=keep('vr7f') }}
    else {{
      await anim(1000,t=>bloom(1-ease(t))); window.__vrPaint=0;
      await anim(1100,t=>home(1-ease(t)));
      await anim(1700,t=>sw(1-ease(t))); platter.style.transform=`translateX(0px) ${{PLT}} rotate(0deg)`; platter.style.opacity=''; state=keep('vr7e') }}
    quiet=performance.now() }}
  // scrolling on again: the turned-over card slides off the platter to the left and the card beneath it shows the finished film
  async function slide(out){{ state='busy'; showVid(-1);
    await anim(1100,t=>{{ const e=out?ease(t):1-ease(t), lift=Math.sin(Math.PI*e)*.6+e*.4;
      card.style.transform=`translateZ(${{(lift*160).toFixed(1)}}px) translateY(${{(e*2300).toFixed(1)}}px) rotateZ(${{(e*-9).toFixed(2)}}deg) rotateY(180deg)` }});
    card.style.visibility=out?'hidden':''; if(!out) card.style.transform='rotateY(180deg)';
    showVid(out?2:1); state=keep(out?'vr7d':'vr7c'); quiet=performance.now() }}
  {{ let d0=null; ball.addEventListener('pointerdown',e=>{{d0=[e.clientX,e.clientY]}});
    ball.addEventListener('click',e=>{{ if(!d0||Math.hypot(e.clientX-d0[0],e.clientY-d0[1])>6) return; if(state==='vr7') toV7b() }}) }}
  // right goblet: forward (fill, then bring the tray); left goblet: back (take the tray away, then empty the ball)
  cups.forEach(o=>o.addEventListener('click',e=>{{e.stopPropagation(); const fwd=o.classList.contains('r');
    if(fwd){{ state==='idle'?toast(1):state==='full'?serve():0 }} else {{ state==='tray'?unserve():state==='full'?close():0 }} }}));
  addEventListener('hashchange',()=>{{ window.__vr5=0; window.__vr6=0; window.__vr7=0; platter.style.visibility='hidden'; platter.style.transform=''; platter.style.opacity=''; window.__vrPaint=0; platter.querySelectorAll('video').forEach(v=>{{try{{v.pause()}}catch(e){{}}}}); platter.querySelector('.pl-card.c1').style.transform=''; platter.querySelector('.pl-card.c1').style.visibility=''; ['.pl-card.c2','.pl-lace','.pl-dome'].forEach(q=>{{const o=platter.querySelector(q); o.style.transform=''; o.style.visibility=''; o.style.opacity=''; o.style.filter=''}}); ball.querySelector('.vrtrump').style.opacity=''; reelsOff(); eat.forEach(o=>{{o.style.transform='';o.style.opacity='';o.style.zIndex=''}}); scr.style.visibility=''; cuts.forEach(o=>{{o.style.visibility='hidden';o.style.opacity='0';o.style.transform=''}}); window.__vrScreen&&window.__vrScreen(false); cancelAnimationFrame(loop); ball.style.translate=''; ball.style.zIndex=''; ball.style.rotate=''; rot=0; panel.classList.remove('on'); try{{vid.pause()}}catch(e){{}} ball.classList.remove('wine'); set(0,0); clearKeys(); cups.forEach(c=>{{c.style.transform=''; c.style.opacity=''}}); pg.querySelectorAll('.vrcup.tip').forEach(t=>{{t.style.opacity='0'; t.style.visibility='hidden'}}); state=keep('idle') }});
  addEventListener('wheel',e=>{{ if(state==='idle'||!pg.classList.contains('on')) return; e.stopPropagation();       // don't change page while a toast is under way
    if(performance.now()-quiet<700) return;                                                  // let a trackpad's glide die out first
    if(state==='tray'&&e.deltaY>20) toV5(); else if(state==='vr5'&&e.deltaY<-20) fromV5(); else if(state==='vr5'&&e.deltaY>20) toV6(); else if(state==='vr6'&&e.deltaY<-20) fromV6(); else if(state==='vr6'&&e.deltaY>20) toV7(); else if(state==='vr7'&&e.deltaY<-20) fromV7(); else if(state==='vr7b'&&e.deltaY<-20) fromV7b(); else if(state==='vr7b'&&e.deltaY>20) flip(1); else if(state==='vr7c'&&e.deltaY<-20) flip(0); else if(state==='vr7c'&&e.deltaY>20) slide(1); else if(state==='vr7d'&&e.deltaY<-20) {{ card.style.visibility=''; slide(0) }} else if(state==='vr7d'&&e.deltaY>20) bare(1); else if(state==='vr7e'&&e.deltaY<-20) bare(0); else if(state==='vr7e'&&e.deltaY>20) swallow(1); else if(state==='vr7f'&&e.deltaY<-20) swallow(0); }},{{capture:true}});   // VR 4 <-> VR 5 by scrolling      // don't change page while a toast is under way
  // on load: replay the steps to the remembered one in a blink (fill, tray, VR 5, VR 6)
  (async()=>{{ const want=__keep.get('vr4s'), ORDER=['idle','full','tray','vr5','vr6','vr7','vr7b','vr7c','vr7d','vr7e','vr7f'], k=ORDER.indexOf(want); if(k<1||location.hash!=='#vr') return;
    for(let n=0;n<100&&(window.__vr4||0)<.99;n++) await wait(50); if((window.__vr4||0)<.99) return;
    FAST=.0005; try{{ await toast(1); if(k>1) await serve(); if(k>2) await toV5(); if(k>3) await toV6(); if(k>4) await toV7(); if(k>5) await toV7b(); if(k>6) await flip(1); if(k>7) await slide(1); if(k>8) await bare(1); if(k>9) await swallow(1) }} finally {{ FAST=1 }} }})();
}})();

// VR 3: the story, a page at a time on the right-hand plate. Click its upper half to go back, its lower half to go on;
// a new plate slides in each time.
(()=>{{
  const PAGES={{}}, H='<h4>Story background &amp; player role</h4>';
  PAGES.story=[
    H+'<p>The story is set in late fifteenth-century Spain, in the palace of Torrijos near Toledo. This is the residence of the Castilian noble couple Gutierre de C&aacute;rdenas and Teresa Enr&iacute;quez.</p>',
    H+'<p>The player takes on the role of a banquet servant working in the palace and lives through one evening in first person, from the start of the feast until after the guests have gone.</p>',
    '<h4>The room</h4><p>The film imagines the room this ceiling originally belonged to as a private reception hall, where the owners entertained close guests. It is a fairly intimate space.</p>',
    '<h4>The room</h4><p>An ornate wooden ceiling stretches overhead, its gold geometric patterns flickering in the candlelight. Below it, a plaster frieze runs around the room, with an Arabic inscription repeated along it: <q>You drink in joy.</q></p>',
    '<h4>The feast</h4><p>The tables are laid with food, wine glasses and vessels of water, and the room is filled with talk, laughter, music and the clink of cups.</p>',
    '<h4>The feast</h4><p>For the guests, this is a place of enjoyment. For the player, it is a familiar workplace. The player moves along the sides of the tables, bringing food, refilling drinks and clearing empty cups.</p>',
    '<h4>The feast</h4><p>Now and then, the ceiling&rsquo;s reflection appears on the surface of the soup or on a polished vessel, but it vanishes as soon as the tray moves or another guest calls out.</p>',
    '<h4>After the guests</h4><p>Only when the guests have left and the clearing up is done does the exhausted servant lie down on the floor. He first sees the inscription above him, then looks up at the whole ceiling.</p>',
    '<h4>After the guests</h4><p>The room he has spent the whole night serving in finally gives him a moment to look in peace.</p>',
    '<h4>A note</h4><p>The use of the room as a private reception hall is based on what research suggests it may have been used for. The banquet and the servant&rsquo;s experience are fictional. It is located in the palace of a Christian noble family&hellip;</p>'];
  PAGES.script=[
    '<h4>Act 1 &middot; Reflection in the Soup</h4><p>First-person view. In the bowl of soup in front of the player, the gold patterns of the ceiling are briefly reflected. All around is the splendid banqueting space, and talk and music slowly rise. Someone calls for the next dish. The player carries the tray out, the surface of the soup ripples, and the reflection disappears.</p>',
    '<h4>Act 2 &middot; The Feast in Full Swing</h4><p>The player serves at the banquet, carrying out simple actions such as handing over plates and clearing cups. The ceiling&rsquo;s patterns now and then appear as reflections in wine jugs and cups, but each time they are interrupted by another call. The candlelight, laughter and music grow livelier and livelier.</p>',
    '<h4>Act 3 &middot; Endless Work</h4><p>Through ellipsis in time, the food turns into leftovers and the candles burn lower. The player keeps serving the feast, and the sound of his own breathing becomes clearer. The ceiling overhead stays as magnificent as ever, but every moment he might spend looking at it is taken up by work.</p>',
    '<h4>Act 4 &middot; The Guests Leave</h4><p>One by one, the guests leave and the music stops. All that remains in the room are cups, plates and messy tables. The player finishes clearing up and puts down the last bowl. At last it is quiet, and no one calls for him.</p>',
    '<h4>Act 5 &middot; Collapsing from Exhaustion</h4><p>Leaning on the edge of a table, the servant slides wearily down to sit on the floor, then lies down. A brief fade to black completes the change of viewpoint. His breathing gradually steadies, and the inscription below the ceiling comes into view: <q>You drink in joy.</q></p>',
    '<h4>Act 6 &middot; Looking Up at the Whole</h4><p>His gaze moves up from the inscription, and the whole ceiling finally opens out before him. The fragments of pattern he glimpsed in reflections earlier now clearly join together. He shifts slightly, but in the end stays where he is, quietly looking.</p>',
    '<h4>Act 7 &middot; Shared Gaze</h4><p>The ceiling stays still. The candlelight slowly changes into modern exhibition lighting, and faint footsteps and murmurs drift in from somewhere in a museum. The servant from history and today&rsquo;s visitor meet in the same upward gaze. Fade out.</p>'];
  // one controller per plate
  document.querySelectorAll('.vrplate[data-pages]').forEach(pl=>{{
    const P=PAGES[pl.dataset.pages]; let [cur,nxt]=[...pl.querySelectorAll('.flip')]; let i=0, busy=false;
    const fill=(f,k)=>{{f.querySelector('.ptext').innerHTML=P[k]; f.querySelector('.pnum').textContent=(k+1)+' / '+P.length}};
    const show=()=>fill(cur,i);
    // one plate glides up out of view while the next rides up right behind it, like plates on a conveyor (reversed going back)
    const GAP=1010, EASE='transform .95s cubic-bezier(.62,0,.32,1)';
    function turn(d){{ const j=i+d; if(busy||j<0||j>=P.length) return; busy=true;
      fill(nxt,j); nxt.style.transition='none'; nxt.style.transform=`translateY(${{d*GAP}}px)`; nxt.style.visibility=''; nxt.removeAttribute('aria-hidden'); nxt.offsetWidth;
      cur.style.transition=nxt.style.transition=EASE;
      cur.style.transform=`translateY(${{-d*GAP}}px)`; nxt.style.transform='translateY(0)';
      setTimeout(()=>{{ cur.style.visibility='hidden'; cur.setAttribute('aria-hidden','true'); [cur,nxt]=[nxt,cur]; i=j; busy=false }},960)}}
    pl.addEventListener('click',e=>{{ if(window.getSelection&&String(getSelection()).length) return;
      const r=pl.getBoundingClientRect(); turn(e.clientY<r.top+r.height/2?-1:1) }});
    pl.addEventListener('mousemove',e=>{{const r=pl.getBoundingClientRect(); const up=e.clientY<r.top+r.height/2;
      pl.style.cursor=(up&&i>0)?'n-resize':(!up&&i<P.length-1)?'s-resize':'default'}});
    addEventListener('hashchange',()=>{{i=0; busy=false; [cur,nxt].forEach(f=>{{f.style.transition='none';f.style.transform=''}}); nxt.style.visibility='hidden'; cur.style.visibility=''; show()}});
    show();
  }});
}})();

// VR pages: the wheel moves between VR 1 and VR 2; the ball shrinks and empties, the rings surge forward
(()=>{{
  const pg=document.getElementById('pg-vr'), ball=pg&&pg.querySelector('.vrball'); if(!ball) return;
  let target=0, cur=0, acc=0, lock=0, raf=0;
  const ease=t=>t<.5?2*t*t:1-(-2*t+2)**2/2;
  const plates2=[...pg.querySelectorAll('.vrplate')], cups=[...pg.querySelectorAll('.vrcup:not(.tip)')];
  const papers=[...pg.querySelectorAll('.vrp')].map(o=>{{const l=o.classList.contains('l');
    return {{o,l,pair:+o.dataset.pair,cx:parseFloat(o.style.left)+parseFloat(o.style.width)/2-960,cy:parseFloat(o.style.top)+parseFloat(o.style.height)/2-540}}}});
  const NP=Math.max(1,...papers.map(p=>p.pair+1)), MAX=NP+2;   // pages: 0 = VR 1, 1..NP = VR 2 sheet pairs, NP+1 = VR 3, NP+2 = VR 4
  const RX=622, RY=430;
  function render(){{const e=ease(Math.min(1,cur)); window.__vrPage=e;
    const f=ease(Math.max(0,Math.min(1,cur-NP)));                 // VR 3: the ball stays, but empties out
    const g=ease(Math.max(0,Math.min(1,cur-NP-1)));               // VR 4: the plates roll away again and the ball is left empty for the model
    window.__vrEmpty=f; window.__vrDish=f*(1-g); window.__vr4=g; ball.style.scale=String((1-.42*e)*(1+1.0*(window.__vrGrow||0)));
    cups.forEach(o=>{{const d=o.classList.contains('l')?-1:1; o.style.visibility=g>0?'':'hidden'; o.style.opacity=String(g); o.style.translate=`${{d*(1-g)*420}}px ${{-(1-g)*160}}px`}});
    plates2.forEach(o=>{{const d=o.classList.contains('l')?-1:1, k=f*(1-g);       // VR 3: two big plates roll in from the sides
      o.style.visibility=k>0?'':'hidden'; o.style.opacity=String(k); o.style.transform=`translateX(${{d*(1-k)*520}}px) rotate(${{d*(1-k)*120}}deg)`}});
    const ph=Math.max(0,cur-1);                                   // how far we have turned through the pairs of sheets
    papers.forEach(p=>{{const o=p.o, dir=p.l?-1:1;
      if(p.pair===0&&cur<1){{                                      // VR 1 -> VR 2: the first two sheets slide in from the sides
        const k=Math.max(0,Math.min(1,(cur-.35)/.65)), ek=ease(k);
        o.style.opacity=ek; o.style.visibility=k>0?'':'hidden'; o.style.zIndex=10;
        o.style.transform=`translateX(${{dir*(1-ek)*160}}px) rotate(${{dir*(1-ek)*4}}deg)`; return}}
      // VR 2: the sheets ride round the ball clockwise, as if on the inside of a fisheye: the left one rises over the top,
      // the right one sinks under the bottom, shrinking and squeezing as they go, while the next pair comes round into their places
      const rel=ph-p.pair; if(Math.abs(rel)>=1){{o.style.visibility='hidden'; o.style.opacity=0; return}}
      const th=(p.l?Math.PI:0)+rel*Math.PI/2, x=Math.cos(th)*RX, y=Math.sin(th)*RY;
      const c=Math.cos(rel*Math.PI/2), s=.22+.78*Math.pow(c,1.3);
      const squeeze=.55+.45*c;                                     // flattened towards the rim, like in a fisheye
      const radial=th+Math.PI/2;                                   // line the squeeze up with the way it is travelling
      o.style.visibility=''; o.style.opacity=Math.min(1,c*1.6); o.style.zIndex=Math.round(10+c*10);
      o.style.transform=`translate(${{x-p.cx}}px,${{y-p.cy}}px) rotate(${{rel*28}}deg) scale(${{s}}) scaleY(${{squeeze}})`}});
  }}
  function tick(){{const d=target-cur; cur+=d*.09; if(Math.abs(d)<.001) cur=target; render(); raf=cur!==target?requestAnimationFrame(tick):0}}
  function go(t){{t=Math.max(0,Math.min(MAX,t)); if(t===target) return; window.__vrBoost&&window.__vrBoost((t-target)*1.2); target=t; __keep.set('vr',t); if(!raf) raf=requestAnimationFrame(tick)}}
  pg.addEventListener('wheel',e=>{{e.preventDefault(); const now=performance.now(); if(now<lock) return;
    acc+=e.deltaY; if(Math.abs(acc)>40){{go(target+Math.sign(acc)); acc=0; lock=now+700}}}},{{passive:false}});
  addEventListener('keydown',e=>{{if(!pg.classList.contains('on')) return; if(e.key==='ArrowDown'||e.key==='PageDown') go(target+1); if(e.key==='ArrowUp'||e.key==='PageUp') go(target-1)}});
  addEventListener('hashchange',()=>{{target=cur=0; __keep.set('vr',0); render()}});
  if(location.hash==='#vr'){{const s=+__keep.get('vr')||0; target=cur=Math.max(0,Math.min(MAX,s))}}
  window.__vrRender=render;
  render();
}})();

// VR: the ball. A WebGL sphere you can turn by dragging; the calendar page is wrapped round it with a gentle fisheye,
// grid paper round the back. Its outline is a wobbly hand-drawn line that keeps redrawing itself.
(()=>{{
  const box=document.querySelector('.vrball'); if(!box) return;
  const cv=box.querySelector('canvas'), svg=box.querySelector('svg'), pg=document.getElementById('pg-vr');
  const gl=cv.getContext('webgl',{{premultipliedAlpha:true,alpha:true,antialias:true}});
  // --- hand-drawn rim ---
  const paths=[...svg.querySelectorAll('path')];
  const wob=()=>{{const ph=Array.from({{length:8}},()=>Math.random()*6.28); return (r0,amp,jit)=>{{let d='';
    for(let i=0;i<=96;i++){{const t=i/96*Math.PI*2; let r=r0; for(let k=2;k<8;k++) r+=amp/k*Math.sin(k*t+ph[k]); r+=(Math.random()-.5)*jit;
      d+=(i?'L':'M')+(430+Math.cos(t)*r).toFixed(1)+' '+(430+Math.sin(t)*r).toFixed(1)}} return d+'Z'}}}};
  setInterval(()=>{{ if(!pg.classList.contains('on')) return; paths[0].setAttribute('d',wob()(422,5,1.6)); paths[1].setAttribute('d',wob()(426,7,2.2)) }},110);
  paths[0].setAttribute('d',wob()(422,5,1.6)); paths[1].setAttribute('d',wob()(426,7,2.2));
  if(!gl) return;
  const vs=`attribute vec2 p;varying vec2 q;void main(){{q=p;gl_Position=vec4(p,0.,1.);}}`;
  const fs=`precision highp float;varying vec2 q;uniform sampler2D T;uniform vec2 TS,TC;uniform mat3 R;uniform float K;uniform sampler2D T2;uniform vec2 TS2;uniform float K2;uniform sampler2D T3;uniform float K3;uniform float WINE;uniform vec2 WH;uniform sampler2D T4;uniform vec3 PC[3],PN[3],PU[3],PV[3];uniform float PR[3];uniform sampler2D T5;uniform float K5,SB;uniform sampler2D T6;uniform float K6,S6;
  const float SR=720.;const float PI=3.14159265;
  vec3 grid(vec2 P){{vec2 g=abs(fract((P+vec2(22.5))/45.)-.5)*45.;float l=smoothstep(1.4,.4,min(g.x,g.y));
    return mix(vec3(240.,238.,227.)/255.,vec3(200.,205.,220.)/255.,l*.8);}}
  float dish(float r){{return .075*smoothstep(.5,.76,r)+.022*smoothstep(.76,.97,r)-.012*smoothstep(.975,1.,r);}}   // a shallow plate: flat well, sloping wall, wide rim
  void main(){{float r2=dot(q,q);if(r2>1.)discard;
    vec3 n=vec3(q,sqrt(1.-r2));vec3 d=R*n;
    float th=acos(clamp(d.z,-1.,1.));float l=length(d.xy);vec2 dir=l>1e-5?d.xy/l:vec2(0.);
    vec2 P=dir*(th/(PI*.5))*SR;P.y=-P.y;                       // equidistant fisheye: centre a little magnified, rim squeezed
    vec2 uv=(TC+P)/TS;vec3 c=grid(TC+P);
    if(uv.x>0.&&uv.x<1.&&uv.y>0.&&uv.y<1.){{vec4 t=texture2D(T,uv);c=mix(c,t.rgb,t.a*K);}}
    vec2 P2=dir*(th/(PI*.5))*TS2.x*.49;P2.y=-P2.y;vec2 uv2=(TS2*.5+P2)/TS2;      // VR 2: the Torrijos ceiling, seen from below like a dome
    vec2 e2=min(uv2,1.-uv2);float m2=smoothstep(0.,.012,min(e2.x,e2.y));
    if(m2>0.)c=mix(c,texture2D(T2,uv2).rgb,m2*K2);
    if(K3>0.){{                                       // VR 3: one damascene plate, a real dish, filling the glass
      vec3 oo=R*vec3(q,1.5), dd=R*vec3(0.,0.,-1.);
      vec3 C=PC[0],N=PN[0],U=PU[0],V=PV[0]; float RP=PR[0];
      float den=dot(dd,N), s0=dot(oo-C,N);
      if(abs(den)>1e-4){{
        float t1=(.14-s0)/den, t2=(-.05-s0)/den, ta=min(t1,t2), tb=max(t1,t2);
        float hitT=-1.; float side=0.; float ps=1.;
        for(int k=0;k<72;k++){{
          float t=mix(ta,tb,float(k)/71.); vec3 lp=oo+t*dd-C;
          vec2 xy=vec2(dot(lp,U),dot(lp,V))/RP; float rho=length(xy), sN=dot(lp,N);
          if(rho<1.){{ float top=dish(rho), bot=top-.028;
            if(sN<=top&&sN>=bot){{ hitT=t; side=(ps>top)?1.:((ps<bot)?-1.:1.); break; }} }}
          ps=sN;
        }}
        if(hitT>0.){{
          vec3 lp=oo+hitT*dd-C; vec2 xy=vec2(dot(lp,U),dot(lp,V))/RP; float rho=max(length(xy),1e-4);
          float g=(dish(rho+.004)-dish(rho-.004))/.008/RP;                      // slope of the dish wall
          vec3 rad=(xy.x*U+xy.y*V)/rho;
          vec3 Ns=normalize(N-g*rad); if(side<0.) Ns=-Ns;
          if(rho>.985) Ns=normalize(rad+N*.2*side);                             // rounded lip
          vec3 Nv=vec3(dot(R[0],Ns),dot(R[1],Ns),dot(R[2],Ns));                   // back into view space
          vec3 base=side>0.?texture2D(T3,vec2((xy.x*.5+.5)/3.,.5-xy.y*.5)).rgb:vec3(.07,.065,.06);
          float lum=dot(base,vec3(.3,.59,.11)), gold=smoothstep(.22,.55,lum);
          vec3 L=normalize(vec3(-.45,.6,.65)), rv=reflect(vec3(0.,0.,-1.),Nv);
          float dif=max(0.,dot(Nv,L));
          vec3 env=mix(vec3(.08,.08,.1),vec3(.95,.96,1.),smoothstep(-.3,.9,rv.y))
                  +vec3(1.)*exp(-pow((rv.x+.35)*5.,2.))*smoothstep(.1,.5,rv.y)*1.2;   // a soft sky and a bright window in the reflection
          float fr=.25+.75*pow(1.-max(0.,Nv.z),3.);
          vec3 col=base*(.38+.8*dif);
          col+=env*mix(vec3(.16),base*1.5,gold)*fr*1.1;                           // glossy black steel, gold that mirrors the light
          col+=pow(max(0.,dot(rv,L)),70.)*mix(vec3(.85),vec3(1.,.86,.55),gold)*1.4;
          c=mix(c,col,K3);
        }}
      }}
    }}
    if(K6>0.){{                                       // VR 7: the poster wrapped right round the inside of the ball, like a panorama on a globe,
      float lon=atan(d.x,d.z), lat=asin(clamp(d.y,-1.,1.));           // a true 360 x 180 panorama: every way you look is undistorted; S6 >1 while it is still growing
      vec2 uv6=vec2(.5+lon/(2.*PI)*S6, .5-lat/PI*S6);
      float m6=S6>1.001?smoothstep(0.,.03,min(min(uv6.x,1.-uv6.x),min(uv6.y,1.-uv6.y))):1.; uv6.x=fract(uv6.x);
      c=mix(c,texture2D(T6,vec2(uv6.x,clamp(uv6.y,.001,.999))).rgb,K6*m6);
    }}
    if(K5>0.){{                                       // VR 6: the storyboard in order round the ball's equator, 6 frames to a turn
      float FPR=6., lonv=atan(n.x,n.z), lat=asin(clamp(n.y,-1.,1.)), hh=PI/FPR/1.62;
      float x=SB+lonv/(2.*PI)*FPR, fy=.5-lat/(2.*hh);
      if(x>=0.&&x<68.&&fy>-.06&&fy<1.06){{ float i=floor(x), fx=fract(x);
        float m=step(.025,fx)*step(fx,.975)*step(0.,fy)*step(fy,1.);
        vec3 t=texture2D(T5,vec2((mod(i,12.)+mix(.004,.996,fx))/12.,(floor(i/12.)+mix(.004,.996,clamp(fy,0.,1.)))/6.)).rgb;
        c=mix(c,mix(vec3(.55,.42,.27),t,m),K5); }}               // a strip of film: brown edges and gaps between the frames
    }}
    float rim=pow(1.-n.z,2.);c=c*(1.-.35*rim)+vec3(0.,.184,.655)*.12*rim;   // darker and a touch blue towards the edge
    vec2 h=(q-vec2(-.35,.42))/vec2(.32,.18);c+=.18*exp(-dot(h,h));            // window highlight, fixed to the glass
    if(WINE>0.){{ float wd=length(q-WH), wm=smoothstep(WINE*2.3,WINE*2.3-.18,wd);    // the wine ball spreads out from where the drop fell
      c=mix(c,texture2D(T4,vec2(q.x*.5+.5,.5-q.y*.5)).rgb,wm); }}
    float a=smoothstep(1.,.992,sqrt(r2));gl_FragColor=vec4(c*a,a);}}`;
  const sh=(t,s)=>{{const o=gl.createShader(t);gl.shaderSource(o,s);gl.compileShader(o);return o}};
  const pr=gl.createProgram();gl.attachShader(pr,sh(gl.VERTEX_SHADER,vs));gl.attachShader(pr,sh(gl.FRAGMENT_SHADER,fs));gl.linkProgram(pr);
  if(!gl.getProgramParameter(pr,gl.LINK_STATUS)) return;
  gl.useProgram(pr);
  const b=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,1,-1,-1,1,1,1]),gl.STATIC_DRAW);
  const ap=gl.getAttribLocation(pr,'p');gl.enableVertexAttribArray(ap);gl.vertexAttribPointer(ap,2,gl.FLOAT,false,0,0);
  const U=n=>gl.getUniformLocation(pr,n);
  const tex=gl.createTexture(), img=new Image(); let ready=false;
  img.onload=()=>{{gl.bindTexture(gl.TEXTURE_2D,tex);gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL,false);
    gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,img);
    [gl.TEXTURE_WRAP_S,gl.TEXTURE_WRAP_T].forEach(k=>gl.texParameteri(gl.TEXTURE_2D,k,gl.CLAMP_TO_EDGE));
    gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,gl.LINEAR);
    gl.uniform2f(U('TS'),img.width,img.height);gl.uniform2f(U('TC'),510,652);gl.uniform1i(U('T'),0);ready=true;box.classList.add('gl')}};
  img.src='vr/card.webp';
  const tex2=gl.createTexture(), img2=new Image();
  img2.onload=()=>{{gl.activeTexture(gl.TEXTURE1);gl.bindTexture(gl.TEXTURE_2D,tex2);gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL,false);
    gl.texImage2D(gl.TEXTURE_2D,0,gl.RGB,gl.RGB,gl.UNSIGNED_BYTE,img2);
    [gl.TEXTURE_WRAP_S,gl.TEXTURE_WRAP_T].forEach(k=>gl.texParameteri(gl.TEXTURE_2D,k,gl.CLAMP_TO_EDGE));
    gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,gl.LINEAR);
    gl.uniform2f(U('TS2'),img2.width,img2.height);gl.uniform1i(U('T2'),1);gl.activeTexture(gl.TEXTURE0)}};
  gl.uniform1f(U('K2'),0); img2.src='vr/ceiling.jpg';
  const tex3=gl.createTexture(), img3=new Image();
  img3.onload=()=>{{gl.activeTexture(gl.TEXTURE2);gl.bindTexture(gl.TEXTURE_2D,tex3);gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL,false);
    gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,img3);
    [gl.TEXTURE_WRAP_S,gl.TEXTURE_WRAP_T].forEach(k=>gl.texParameteri(gl.TEXTURE_2D,k,gl.CLAMP_TO_EDGE));
    gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,gl.LINEAR);
    gl.uniform1i(U('T3'),2);gl.activeTexture(gl.TEXTURE0)}};
  gl.uniform1f(U('K3'),0); img3.src='vr/plates.webp';
  const tex4=gl.createTexture(), img4=new Image();
  img4.onload=()=>{{gl.activeTexture(gl.TEXTURE3);gl.bindTexture(gl.TEXTURE_2D,tex4);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGB,gl.RGB,gl.UNSIGNED_BYTE,img4);
    [gl.TEXTURE_WRAP_S,gl.TEXTURE_WRAP_T].forEach(k=>gl.texParameteri(gl.TEXTURE_2D,k,gl.CLAMP_TO_EDGE));
    gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,gl.LINEAR);
    gl.uniform1i(U('T4'),3);gl.activeTexture(gl.TEXTURE0)}};
  img4.src='vr/wineball.jpg';
  const tex5=gl.createTexture(), img5=new Image();
  img5.onload=()=>{{gl.activeTexture(gl.TEXTURE4);gl.bindTexture(gl.TEXTURE_2D,tex5);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGB,gl.RGB,gl.UNSIGNED_BYTE,img5);
    [gl.TEXTURE_WRAP_S,gl.TEXTURE_WRAP_T].forEach(k=>gl.texParameteri(gl.TEXTURE_2D,k,gl.CLAMP_TO_EDGE));
    gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,gl.LINEAR);
    gl.uniform1i(U('T5'),4);gl.activeTexture(gl.TEXTURE0)}};
  img5.src='vr/board.jpg';
  const tex6=gl.createTexture(), img6=new Image();
  img6.onload=()=>{{gl.activeTexture(gl.TEXTURE5);gl.bindTexture(gl.TEXTURE_2D,tex6);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGB,gl.RGB,gl.UNSIGNED_BYTE,img6);
    [gl.TEXTURE_WRAP_S,gl.TEXTURE_WRAP_T].forEach(k=>gl.texParameteri(gl.TEXTURE_2D,k,gl.CLAMP_TO_EDGE));
    gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,gl.LINEAR);
    gl.uniform1i(U('T6'),5);gl.activeTexture(gl.TEXTURE0)}};
  img6.src='vr/paint.webp';
  let sb0=null; const FPR=2*Math.PI*312/500, SB0=-2.35, SBEND=67.5, SBSPD=.4*2*Math.PI/FPR;   // VR 6: frames per turn so the strip and the ball move together; start just off the right edge; ~2.5 s a frame   // VR 6 storyboard: where it started, last frame centred, turn speed (rad/s, about 2.5 s a frame)
  // where the plates float inside the ball (ball-space, radius 1), how big they are and how fast they turn
  const PL=[{{c:[0,-.02,-.04],r:.86,w:.33,ph:0}}];
  function plates(now){{const t=now/1000, C=[],N=[],Uv=[],V=[],Rr=[];
    PL.forEach((o,i)=>{{const a=.38*Math.sin(o.ph+t*o.w), b=.32+.12*Math.sin(t*.47);   // rocks gently, tipped back a little so the rim and the well show
      const n=[Math.sin(a)*Math.cos(b),Math.sin(b),Math.cos(a)*Math.cos(b)], u=[Math.cos(a),0,-Math.sin(a)];
      const v=[n[1]*u[2]-n[2]*u[1],n[2]*u[0]-n[0]*u[2],n[0]*u[1]-n[1]*u[0]];
      C.push(o.c[0],o.c[1]+.02*Math.sin(t*.8+i*2),o.c[2]); N.push(...n); Uv.push(...u); V.push(...v); Rr.push(o.r)}});
    while(C.length<9){{C.push(0,0,0);N.push(0,0,1);Uv.push(1,0,0);V.push(0,1,0);Rr.push(0)}} gl.uniform3fv(U('PC[0]'),C);gl.uniform3fv(U('PN[0]'),N);gl.uniform3fv(U('PU[0]'),Uv);gl.uniform3fv(U('PV[0]'),V);gl.uniform1fv(U('PR[0]'),Rr)}}
  // --- turning ---
  let yaw=0,pitch=0,vy=0,vp=0,drag=null,idle=0,last=0;
  window.__vrRot=()=>[yaw,pitch];   // VR 4: Juan inside the ball turns with it
  let wt=0,wy=.35,wp=0,wvy=0,wvp=0;   // VR 4 wander: when to pick a new direction, the speeds it heads for, the speeds it has now
  const size=()=>{{const d=Math.min(2,devicePixelRatio||1), w=box.clientWidth; cv.width=Math.round(w*d); cv.height=Math.round(w*d)}};
  addEventListener('resize',size); size();
  box.addEventListener('pointerdown',e=>{{drag={{x:e.clientX,y:e.clientY,t:performance.now()}};box.classList.add('drag');box.setPointerCapture(e.pointerId)}});
  box.addEventListener('pointermove',e=>{{if(!drag) return; const k=3/box.clientWidth, now=performance.now(), dx=e.clientX-drag.x, dy=e.clientY-drag.y;
    yaw+=dx*k; pitch-=dy*k; pitch=Math.max(-1.3,Math.min(1.3,pitch)); const dt=Math.max(8,now-drag.t); vy=dx*k/dt*16; vp=-dy*k/dt*16; drag={{x:e.clientX,y:e.clientY,t:now}}}});
  const up=()=>{{drag=null;box.classList.remove('drag');idle=0}};
  box.addEventListener('pointerup',up);box.addEventListener('pointercancel',up);
  function frame(now){{
    requestAnimationFrame(frame); if(!ready||!pg.classList.contains('on')){{last=0;return}}
    const dt=last?Math.min(.05,(now-last)/1000):0; last=now;
    if(!drag){{ yaw+=vy*dt*60; pitch+=vp*dt*60; vy*=Math.pow(.04,dt); vp*=Math.pow(.04,dt); idle+=dt;
      const k6=window.__vr6r||0, pk=window.__vrPaint||0;
      if(pk>0){{ if(idle>1.6){{ yaw+=(Math.round(yaw/(2*Math.PI))*2*Math.PI-yaw)*Math.min(1,dt*1.5); pitch+=(0-pitch)*Math.min(1,dt*1.5) }} }}   // VR 7: settles back to face the poster
      else if(k6>0){{ if(sb0===null) sb0=yaw+SB0*2*Math.PI/FPR;                // frame 1 starts just off the right edge
        vy*=Math.pow(.2,dt); if(idle>1.2&&(sb0-yaw)*FPR/(2*Math.PI)<SBEND) yaw-=SBSPD*dt*Math.min(1,(idle-1.2)*1.5);   // right to left, on its own, until the end
      }}
      else if((window.__vr4||0)>.5){{ if(idle>1.5){{ const k=Math.min(1,idle-1.5);   // VR 4: turns on its own, every few seconds easing into a new random direction
        if(now>wt){{wt=now+2500+Math.random()*3000; wy=(Math.random()<.5?-1:1)*(.15+Math.random()*.45); wp=(Math.random()-.5)*.6}}
        wvy+=(wy-wvy)*Math.min(1,dt*.8); wvp+=(wp-wvp)*Math.min(1,dt*.8);
        yaw+=wvy*dt*k; pitch+=wvp*dt*k; if(Math.abs(pitch)>.55){{pitch=Math.sign(pitch)*.55; wp=-wp; wvp=-wvp*.5}}}} }}
      else if(idle>3){{yaw+=(Math.round(yaw/(2*Math.PI))*2*Math.PI-yaw)*Math.min(1,dt*1.2); pitch+=(0-pitch)*Math.min(1,dt*1.2)}} }}   // elsewhere: drifts back to the front after a while
    {{ const k6=window.__vr6r||0, pk=window.__vrPaint||0;
      gl.uniform1f(U('K6'),img6.complete&&img6.naturalWidth?pk:0); gl.uniform1f(U('S6'),1./(.3+.7*pk));   // grows from a small patch to the whole way round   // comes up small and grows to fill the glass
      if(k6>0&&sb0!==null&&pk<=0){{ pitch=0; vp=0; const lo=sb0+1.5*2*Math.PI/FPR*-1, sbOf=y=>(sb0-y)*FPR/(2*Math.PI);   // VR 6: left and right only, kept within the strip
        if(sbOf(yaw)<SB0) yaw=sb0-SB0*2*Math.PI/FPR; if(sbOf(yaw)>SBEND) yaw=sb0-SBEND*2*Math.PI/FPR; }}
      if(k6<=0) sb0=null;
      gl.uniform1f(U('K5'),0); window.__vrSB=sb0===null?null:(sb0-yaw)*FPR/(2*Math.PI); }}   // the strip itself is drawn flat on its own canvas, see below
    const cy=Math.cos(-yaw),sy=Math.sin(-yaw),cp=Math.cos(pitch),sp=Math.sin(pitch);
    // R = Ry(-yaw) * Rx(pitch), column-major
    gl.uniformMatrix3fv(U('R'),false,new Float32Array([cy,0,-sy, sy*sp,cp,cy*sp, sy*cp,-sp,cy*cp]));
    gl.uniform1f(U('WINE'),window.__vrWine||0); const wh=window.__vrWineHit||[0,.95]; gl.uniform2f(U('WH'),wh[0],wh[1]);
    const e=window.__vrPage||0; gl.uniform1f(U('K'),1-Math.min(1,e*1.6)); gl.uniform1f(U('K2'),img2.complete&&img2.naturalWidth?Math.max(0,e*1.6-.6)*(1-(window.__vrEmpty||0)):0);   // VR 1 calendar fades out, VR 2 ceiling fades in
    const k3=img3.complete&&img3.naturalWidth?(window.__vrDish||0):0; gl.uniform1f(U('K3'),k3); if(k3>0) plates(now);
    gl.viewport(0,0,cv.width,cv.height);gl.clearColor(0,0,0,0);gl.clear(gl.COLOR_BUFFER_BIT);gl.drawArrays(gl.TRIANGLE_STRIP,0,4);
  }}
  requestAnimationFrame(frame);
}})();

// VR 6: the storyboard on a strip of film. It comes in at the right, slides left, and where it crosses the ball it wraps round
// the front of it (squeezed at the rim, a touch taller in the middle, darker at the edges), then lies flat again on the left
(()=>{{
  const pg=document.getElementById('pg-vr'), cv=pg&&pg.querySelector('.vrstrip'), ball=pg&&pg.querySelector('.vrball'); if(!cv) return;
  const ctx=cv.getContext('2d'), img=new Image(); img.src='vr/strip.webp';
  const CW=400, CH=329, COLS=12, NF=68, L=500, HS=411;      // atlas cell; on screen a frame is L x HS art px
  let W=0,H=0,dpr=1;
  function size(){{dpr=Math.min(1.5,devicePixelRatio||1); W=pg.clientWidth; H=pg.clientHeight; cv.width=W*dpr; cv.height=H*dpr}}
  addEventListener('resize',size); size();
  (function draw(){{ requestAnimationFrame(draw);
    const k=window.__vr6r||0, SB=window.__vrSB;
    if(!pg.classList.contains('on')||k<=0||SB==null||!img.complete||!img.naturalWidth){{ if(cv.dataset.on){{ctx.setTransform(1,0,0,1,0,0);ctx.clearRect(0,0,cv.width,cv.height);delete cv.dataset.on}} return }}
    cv.dataset.on=1;
    const s=Math.min(W/1920,H/1080), b=ball.getBoundingClientRect(), pr=pg.getBoundingClientRect();
    const cx=b.left+b.width/2-pr.left, cy=b.top+b.height/2-pr.top, R=b.width/2, RW=R*1.8, CE=Math.cos(Math.asin(1/1.8)), Lp=L*s, Hp=HS*s;
    const z=window.__vr7||0; if(z>=1){{ if(cv.dataset.on){{ctx.setTransform(1,0,0,1,0,0); ctx.clearRect(0,0,cv.width,cv.height); delete cv.dataset.on}} return }}
    const zs=1+1.8*z*z;                                              // VR 7: grows away from the ball and fades
    ctx.setTransform(dpr*zs,0,0,dpr*zs,dpr*cx*(1-zs),dpr*cy*(1-zs)); ctx.clearRect(-W,-H,W*3,H*3); ctx.globalAlpha=1; cv.style.opacity=String(k*(1-z));   // fade the canvas as a whole: slices overlap
    // where it crosses the ball the strip is squeezed a little towards the rim, swells a touch in the middle and darkens at the sides.
    // Every one of these follows a smooth bell over 1.15x the ball's radius, so there is no crease anywhere.
    // Outside the bell the strip is flat, so it is drawn a whole frame at a time; only the bell is drawn in thin slices.
    const R1=R*1.15, A=.38, step=2, SH=A*R1*.5;
    const fAt=x=>{{ const dx=x-cx, t=Math.min(1,Math.abs(dx)/R1); return SB+(dx+Math.sign(dx)*A*R1*(t/2-Math.sin(2*Math.PI*t)/(4*Math.PI)))/Lp }};
    const xAtFlat=(f,sg)=>cx+(f-SB)*Lp-sg*SH;                       // inverse of fAt where the strip is flat
    const x0=Math.max(0,xAtFlat(0,fAt(0)<SB?-1:1)), x1=Math.min(W,xAtFlat(NF,1));
    if(x1<=x0) return;
    // the shadow: a soft band a little below and to the right (a gradient, so no blur to work out every frame)
    {{ const oy=18*s, ox=10*s, g=ctx.createLinearGradient(0,cy-Hp/2+oy-24*s,0,cy+Hp/2+oy+24*s);
      g.addColorStop(0,'rgba(10,30,90,0)'); g.addColorStop(.12,'rgba(10,30,90,.26)'); g.addColorStop(.88,'rgba(10,30,90,.26)'); g.addColorStop(1,'rgba(10,30,90,0)');
      ctx.fillStyle=g; ctx.fillRect(x0+ox,cy-Hp/2+oy-24*s,x1-x0,Hp+48*s) }}
    const cell=(i,u0,u1,xa,xb,h)=>{{ if(i<0||i>=NF||xb<=xa) return; const sx=(i%COLS)*CW, sy=Math.floor(i/COLS)*CH;
      ctx.drawImage(img,sx+u0*CW,sy,Math.max(.5,(u1-u0)*CW),CH,xa,cy-h/2,xb-xa+.4,h) }};
    const flat=(xa,xb)=>{{ if(xb<=xa) return; const fa=fAt(xa), fb=fAt(xb);
      for(let i=Math.floor(fa);i<fb;i++){{ const ua=Math.max(fa,i), ub=Math.min(fb,i+1), sg=Math.sign((xa+xb)/2-cx);
        cell(i,ua-i,ub-i,xAtFlat(ua,sg),xAtFlat(ub,sg),Hp) }} }};
    flat(x0,Math.min(x1,cx-R1)); flat(Math.max(x0,cx+R1),x1);
    for(let x=Math.max(x0,cx-R1);x<Math.min(x1,cx+R1);x+=step){{
      const xe=Math.min(x+step,cx+R1), fa=fAt(x), fb=fAt(xe), t=Math.min(1,Math.abs((x+xe)/2-cx)/R1);
      const q=Math.pow(Math.sin(Math.PI*t),2), w=Math.pow(Math.cos(Math.PI*t/2),2), h=Hp*(1+.03*w), shade=.2*q-.05*w*w;
      const i=Math.floor(fa); if(Math.floor(fb)===i||fb<0) cell(i,fa-i,fb-i,x,xe,h); else {{ const xm=x+(i+1-fa)/(fb-fa)*(xe-x); cell(i,fa-i,1,x,xm,h); cell(i+1,0,fb-i-1,xm,xe,h) }}
      if(Math.abs(shade)>.004&&fb>=0&&fa<NF){{ ctx.fillStyle=shade>0?`rgba(20,25,45,${{shade.toFixed(3)}})`:`rgba(255,252,240,${{(-shade).toFixed(3)}})`; ctx.fillRect(x,cy-h/2,xe-x+.4,h) }}
    }}
  }})();
}})();

// VR: a kaleidoscope of rings: on each ring cats chase rats, rats chase flies, flies chase cats, round and round;
// the rings nest inside one another, turn in alternate directions and keep growing outwards for ever
(()=>{{
  const pg=document.getElementById('pg-vr'); if(!pg) return;
  const cv=pg.querySelector('canvas.kal'), ctx=cv.getContext('2d');
  // two casts for the rings: VR 1-3 cats, rats and flies; VR 4 Juan in his three guises (noble, servant, labourer)
  const mkSet=(SP,N,Z,G)=>{{const imgs=SP.map(([s])=>{{const i=new Image(); i.src=s; return i}}); const L=SP.map(([,w,,,k])=>w*k);
    return {{SP,N,Z,G,imgs,L,trio:L.reduce((a,b)=>a+b,0)}}}};      // SP: src, w, h, faces, extra scale; N: groups per ring; Z: ring-to-ring ratio; G: spacing along the ring
  const SETS=[mkSet([['vr/cat4.webp',417,211,-1,1],['vr/rat5.webp',265,130,-1,1],['vr/fly11.webp',80,78,-1,1.5]],4,1.42,1.35),
              mkSet([['vr/juan1.webp',272,440,1,1],['vr/juan2.webp',194,440,1,1],['vr/juan3.webp',260,440,1,1]],5,1.62,2.1)];   // Juan: fewer per ring, more air between rings
  const R0=40, OMEGA=.22, GROW=.11;                  // base radius, turn speed, zoom speed
  const GAPS=[[318,373],[477,581],[743,925],[1182,1420]];   // VR 6 (art px from the centre): ball..ring 1, ring 1..2, ring 2..3, beyond ring 3
  let W=0,H=0,dpr=1, u=0, last=0, boost=0;
  function size(){{dpr=Math.min(1.5,devicePixelRatio||1); W=pg.clientWidth; H=pg.clientHeight; cv.width=W*dpr; cv.height=H*dpr; cv.style.width=W+'px'; cv.style.height=H+'px'}}
  addEventListener('resize',size); size();
  function ring(m,now,S,alpha,fix){{
    const {{SP,Z,G,imgs,L,trio}}=S, N=fix?fix.N:S.N, oy=fix?fix.oy:0;
    const R=fix?fix.R:R0*Math.pow(Z,m+u); if(R<6) return;
    const sc=(2*Math.PI*R)/(N*trio*G), dirFix=fix?fix.dir:0;                                   // scale so the groups fill the ring
    const dir=dirFix||((m&1)?-1:1), a0=dir*OMEGA*now/1000+m*1.7;
    const fade=Math.min(1,(R-6)/40)*alpha;
    let off=0;
    for(let n=0;n<N;n++) for(let k=0;k<3;k++){{
      const [,w,h,face,ks]=SP[k], len=L[k]*sc*G;
      const phi=a0+dir*(2*Math.PI*(off+len/2)/(N*trio*G*sc)); off+=len;
      const img=imgs[k]; if(!img.complete||!img.naturalWidth) continue;
      const bob=Math.abs(Math.sin(now/90*(k===2&&S===SETS[0]?2.4:1)+n*1.3+k))*h*ks*sc*.04;
      ctx.save(); ctx.globalAlpha=fade;
      ctx.translate(W/2+Math.cos(phi)*(R+bob), H/2+oy+Math.sin(phi)*(R+bob));
      ctx.rotate(phi+Math.PI/2); ctx.scale(dir*face,1);              // face the way the ring turns
      ctx.drawImage(img,-w*ks*sc/2,-h*ks*sc*.9,w*ks*sc,h*ks*sc); ctx.restore();
    }}
  }}
  // VR 4: Juan walks in one long line on a spiral, out of the ball and round, clockwise, growing as he goes
  const KS=.062, STEP=.55, HS=.3;                     // how fast the spiral opens, angle between figures, figure height / radius
  let walk=0;
  function spiral(now,alpha){{
    const S=SETS[1], ball=document.querySelector('.vrball'); const br=ball?ball.offsetWidth/2*.58:200;
    const r0=br*.92, Rmax=Math.hypot(W,H)/2+200, n0=Math.floor(walk/STEP), ph=walk-n0*STEP;
    const iMax=Math.ceil(Math.log(Rmax/r0)/KS/STEP)+1;
    for(let i=iMax;i>=0;i--){{
      const th=i*STEP+ph, r=r0*Math.exp(KS*th); if(r>Rmax) continue;
      const k=(((i-n0)%3)+3)%3, [,w,h,face,ks]=S.SP[k], img=S.imgs[k]; if(!img.complete||!img.naturalWidth) continue;
      const a=th-Math.PI/2+.4;                                          // start the line at the top right of the ball, as drawn
      const hh=r*HS, ww=hh*w/h, bob=Math.abs(Math.sin(now/260+i*1.9))*hh*.03;
      ctx.save(); ctx.globalAlpha=alpha*Math.min(1,(r-r0)/(br*.25));
      ctx.translate(W/2+Math.cos(a)*(r+bob), H/2+Math.sin(a)*(r+bob));
      ctx.rotate(a+Math.PI/2+Math.atan(KS)); ctx.scale(face,1);       // feet towards the middle, walking the way the spiral turns
      ctx.drawImage(img,-ww/2,-hh*.92,ww,hh); ctx.restore();
    }}
  }}
  // VR 7: the animals shoot out of the ball along spiral arms, like a halftone burst: small at the middle, bigger the further out
  const ARMS=4, KB=.28, PADB=1.12, CB=.0008;            // arms, how tightly they wind, gap between animals, size per px of radius
  const BOFF=(()=>{{ const L=SETS[0].SP.map(([,w,,,k])=>w*k*CB); const o=[0]; for(let k=1;k<3;k++) o.push(o[k-1]+(L[k-1]+L[k])/2*PADB);
    return {{o,cyc:o[2]+(L[2]+L[0])/2*PADB}} }})();
  let burstT=0;
  function burst(now,alpha){{
    const S=SETS[0], ball=document.querySelector('.vrball'), b=ball?ball.getBoundingClientRect():{{width:300}};
    const pr=pg.getBoundingClientRect(), bcx=b.width>0?b.left+b.width/2-pr.left:W/2, bcy=b.width>0?b.top+b.height/2-pr.top:H/2;
    const r0=Math.max(40,(ball?ball.offsetWidth/2*(parseFloat(ball.style.scale)||.58):150)*.9), Rmax=Math.hypot(W,H)+250;   // the ball's true radius (its box grows when it is turned)
    window.__arms={{cx:bcx,cy:bcy,r0,KB,ARMS,s:Math.min(W/1920,H/1080),W,H}};
    const jMax=Math.ceil(Math.log(Rmax/r0)/KB/BOFF.cyc)+1, ph=burstT%BOFF.cyc, J0=Math.floor(burstT/BOFF.cyc), hd=Math.atan2(1,KB);
    for(let arm=0;arm<ARMS;arm++) for(let j=jMax;j>=-1;j--) for(let k=0;k<3;k++){{
      const phi=j*BOFF.cyc+BOFF.o[k]+ph; if(phi<0) continue; const r=r0*Math.exp(KB*phi); if(r>Rmax) continue;
      const [,w,h,face,ks]=S.SP[k], img=S.imgs[k]; if(!img.complete||!img.naturalWidth) continue;
      const a=arm*2*Math.PI/ARMS+phi, sc=r*CB*ks, ww=w*sc, hh=h*sc;
      ctx.save(); ctx.globalAlpha=alpha*Math.min(1,(r-r0)/(r0*.6));
      // each one runs or drifts a little on its own: a hop for the cats and rats, a quick flutter for the flies, a slow sway for all
      const id=arm*97+(j-J0)*13+k*5, fly=k===2, sp=fly?5.2:2.6+(((id%7)+7)%7)*.12,   // (j-J0): the same animal keeps its own rhythm as the arm moves on
            t=now/1000*sp+id;
      const hop=(fly?Math.sin(t*2.3)*.5:-Math.abs(Math.sin(t)))*hh*.16, drift=Math.sin(now/1000*.9+id*1.7)*hh*.22;
      const sway=Math.sin(now/1000*1.3+id)*.07+(fly?Math.sin(t*3.1)*.12:Math.sin(t*2)*.04);
      ctx.translate(bcx+Math.cos(a)*r, bcy+Math.sin(a)*r); ctx.rotate(a+hd+sway); ctx.scale(-face,1);   // heading out along the arm
      ctx.drawImage(img,-ww/2+drift,-hh/2+hop,ww,hh); ctx.restore();
    }}
  }}
  function frame(now){{
    requestAnimationFrame(frame); if(!pg.classList.contains('on')){{last=0; return}}
    const dt=last?Math.min(.05,(now-last)/1000):0; last=now;
    boost*=Math.pow(.05,dt); u+=(GROW+boost)*dt; if(u>1e6) u=0; walk+=(.16+boost*.3)*dt;
    ctx.setTransform(dpr,0,0,dpr,0,0); ctx.clearRect(0,0,W,H);
    const Rmax=Math.hypot(W,H)/2+300, g=(window.__vr4||0)*(1-(window.__vr5||0));   // VR 5 brings the animals back          // VR 4 swaps the animals for Juan
    const r6=window.__vr6r||0;                                    // VR 6: the animals leave the zoom and walk round in the gaps between the rings of film
    if(g<1&&r6<1){{ const S=SETS[0], lz=Math.log(S.Z);                       // VR 1-3: rings of cats, rats and flies
      const mLo=Math.floor(Math.log(6/R0)/lz-u)-1, mHi=Math.ceil(Math.log(Rmax/R0)/lz-u)+1;
      for(let m=mHi;m>=mLo;m--) ring(m,now,SETS[0],(1-g)*(1-r6)) }}
    const RL=window.__reels; if(RL){{ const s=Math.min(W/1920,H/1080);                  // VR 6: the three rings of film
      for(const o of RL){{ if(o.op<=0||!o.img.complete||!o.img.naturalWidth) continue;
        ctx.save(); ctx.globalAlpha=o.op; ctx.translate(W/2+(o.x+o.w/2-960)*s, H/2+(o.y+o.h*.5015-540)*s); ctx.rotate(o.rot); ctx.scale(o.sc,o.sc);
        ctx.drawImage(o.img,-o.w/2*s,-o.h*.5015*s,o.w*s,o.h*s); ctx.restore() }} }}
    const z7=window.__vr7||0;                                     // VR 7: they scatter outwards and fade
    if(r6>0&&z7<1){{ const s=Math.min(W/1920,H/1080), S=SETS[0], spread=1+(1.3+.4)*z7*z7;
      GAPS.forEach(([a,b],i)=>{{ const R=(a+b)/2*s*(1+(1.2+i*.35)*z7*z7), hgt=(b-a)*.62*s*(1+.6*z7), sc=hgt/211, N=Math.max(2,Math.round(2*Math.PI*R/(S.trio*S.G*sc)));
        ring(i,now,S,r6*(1-z7),{{R,N,oy:6.5*s,dir:i%2?1:-1}}) }}) }}
    if(g>0) spiral(now,g);
    const z=window.__vr7||0; if(z>0){{ burstT+=.32*dt; burst(now,z) }}
  }}
  // the wheel pushes the zoom forwards or backwards a little
  window.__vrBoost=v=>{{boost=Math.max(-2,Math.min(2,boost+v))}};
  requestAnimationFrame(frame);
}})();

// game 3: hold the left button on the DISPLAY board and drag to scroll through the photos (with a little inertia)
(()=>{{
  const pn=document.querySelector('.g3panel'); if(!pn) return;
  const sc=pn.querySelector('.g3scroll'), bar=pn.querySelector('.g3bar i'), art=pn.closest('.art2');
  const H=pn.offsetHeight, SH=sc.offsetHeight, MIN=Math.min(0,H-SH);
  let y=0, v=0, drag=null, raf=0;
  const sc_=()=>parseFloat((art.style.transform.match(/scale\(([^)]+)\)/)||[0,1])[1]);
  const put=()=>{{sc.style.transform=`translateY(${{y}}px)`; const bh=Math.max(40,H*H/SH), t=MIN?(y/MIN)*(H-12-bh):0; bar.style.height=bh+'px'; bar.style.top=t+'px'}};
  const rub=(t)=>t>0?t*.35:t<MIN?MIN+(t-MIN)*.35:t;
  function glide(){{ if(drag) return; y+=v; v*=.93;
    if(y>0){{y+=(0-y)*.2}} else if(y<MIN){{y+=(MIN-y)*.2}}
    put(); if(Math.abs(v)>.05||y>.5||y<MIN-.5) raf=requestAnimationFrame(glide); else {{y=Math.max(MIN,Math.min(0,y)); put(); raf=0}} }}
  pn.addEventListener('pointerdown',e=>{{if(e.button!==0) return; cancelAnimationFrame(raf); raf=0;
    drag={{y0:e.clientY,start:y,last:e.clientY,t:performance.now(),moved:false}}; pn.setPointerCapture(e.pointerId)}});
  pn.addEventListener('pointermove',e=>{{if(!drag) return; const s=sc_(), dy=(e.clientY-drag.y0)/s;
    if(Math.abs(dy)>4 && !drag.moved){{drag.moved=true; pn.classList.add('drag')}}
    if(!drag.moved) return; const now=performance.now(); v=(e.clientY-drag.last)/s/Math.max(1,(now-drag.t)/16); drag.last=e.clientY; drag.t=now;
    y=rub(drag.start+dy); put()}});
  const end=e=>{{if(!drag) return; const moved=drag.moved; drag=null; pn.classList.remove('drag'); raf=requestAnimationFrame(glide);
    if(!moved && e.type==='pointerup'){{const el=document.elementsFromPoint(e.clientX,e.clientY).find(x=>x.classList&&x.classList.contains('g3ph')); if(el) window.__lbOpen(el,el.getBoundingClientRect())}}}};
  pn.addEventListener('pointerup',end); pn.addEventListener('pointercancel',end);
  pn.addEventListener('wheel',e=>{{ if(MIN===0) return; const ny=y-e.deltaY*.6; if((ny>0&&y>=0)||(ny<MIN&&y<=MIN)) return; e.preventDefault(); e.stopPropagation(); y=Math.max(MIN,Math.min(0,ny)); put()}},{{passive:false}});
  addEventListener('hashchange',()=>{{y=0;v=0;put()}});
  put();
}})();

// game 3: click either browser window to bring it to the front
(()=>{{
  const w=[...document.querySelectorAll('.g3win')]; let z=10;
  const wvs=[...document.querySelectorAll('.g3wv')], sync=()=>wvs.forEach((v,i)=>{{ if(w[i]) v.style.zIndex=w[i].style.zIndex }});   // each flowchart video rides on its window
  // each plays once through and rests on its last frame; leaving game 3 rewinds it for next time
  const tick=()=>wvs.forEach(v=>{{ const on=location.hash==='#game'&&v.style.visibility!=='hidden';
    if(on){{ if(v.paused&&!v.ended){{ v.preload='auto'; v.play().catch(()=>{{}}) }} }}
    else {{ if(!v.paused) v.pause(); if(v.currentTime>0) v.currentTime=0 }} }}); setInterval(tick,500); tick();
  // click a window behind to bring it forward; click the flowchart of the front window to enlarge it
  w.forEach(e=>e.addEventListener('click',ev=>{{
    const front=w.every(o=>o===e||+o.style.zIndex<+e.style.zIndex);
    if(!front){{e.style.zIndex=++z; sync(); return}}
    const r=e.getBoundingClientRect(), k=r.width/e.offsetWidth, [cx,cy,cw,ch]=e.dataset.c.split(',').map(Number);
    const cr={{left:r.left+cx*k, top:r.top+cy*k, width:cw*k, height:ch*k}};
    if(ev.clientX>=cr.left&&ev.clientX<=cr.left+cr.width&&ev.clientY>=cr.top&&ev.clientY<=cr.top+cr.height) window.__lbOpen(e,cr);
  }}));
  w.forEach(e=>e.addEventListener('pointermove',ev=>{{
    const front=w.every(o=>o===e||+o.style.zIndex<+e.style.zIndex); if(!front){{e.style.cursor='pointer';return}}
    const r=e.getBoundingClientRect(), k=r.width/e.offsetWidth, [cx,cy,cw,ch]=e.dataset.c.split(',').map(Number);
    const x=(ev.clientX-r.left)/k, y=(ev.clientY-r.top)/k; e.style.cursor=(x>=cx&&x<=cx+cw&&y>=cy&&y<=cy+ch)?'zoom-in':'default'}}));
}})();

// game 2: click a photograph in the left window to enlarge it; drag the map in the right window to look around
(()=>{{
  document.querySelectorAll('.g2pr').forEach(p=>p.addEventListener('click',()=>window.__lbOpen&&window.__lbOpen(p,p.getBoundingClientRect())));
  const pgL=document.querySelector('.g2pg'), box=document.querySelector('.g2lm'); if(!box) return;
  const mc=box.querySelector('.g2mc'), pin=box.querySelector('.g2pin'), addr=document.querySelector('.g2addr');
  const W=829, H=544, MW=1354, MH=1085, X0=-315, Y0=-288, PX=729, PY=585; let x=X0, y=Y0, drag=null;
  const art=box.closest('.art2'), sc=()=>parseFloat((art.style.transform.match(/scale\(([^)]+)\)/)||[0,1])[1]);
  const put=()=>{{ x=Math.max(W-MW,Math.min(0,x)); y=Math.max(H-MH,Math.min(0,y)); mc.style.left=x+'px'; mc.style.top=y+'px' }};
  // the map first; the red pin opens the building, the address bar goes back
  const photos=on=>{{ if(on) mc.style.transformOrigin=PX+'px '+PY+'px'; pgL.classList.toggle('photos',on);
    addr.textContent=on?'\u25c2 maps \u203a West End Presbyterian Church \u203a photos':'maps \u203a Quioccasin Rd'; addr.classList.toggle('back',on); addr.disabled=!on }};
  box.addEventListener('pointerdown',e=>{{ e.preventDefault(); drag={{px:e.clientX,py:e.clientY,x,y,m:0}}; box.setPointerCapture(e.pointerId) }});
  box.addEventListener('pointermove',e=>{{ if(!drag) return; const k=sc(), dx=e.clientX-drag.px, dy=e.clientY-drag.py; drag.m=Math.max(drag.m,Math.hypot(dx,dy)); x=drag.x+dx/k; y=drag.y+dy/k; put() }});
  const end=e=>{{ if(!drag) return; const moved=drag.m>5; drag=null;
    if(!moved&&e.type==='pointerup'){{ const r=pin.getBoundingClientRect(); if(e.clientX>=r.left&&e.clientX<=r.right&&e.clientY>=r.top&&e.clientY<=r.bottom) photos(true) }} }};
  box.addEventListener('pointerup',end); box.addEventListener('pointercancel',end);
  pin.addEventListener('keydown',e=>{{ if(e.key==='Enter'||e.key===' '){{ e.preventDefault(); photos(true) }} }});
  addr.addEventListener('click',()=>photos(false));
  addEventListener('hashchange',()=>{{ x=X0; y=Y0; put(); photos(false) }});
  photos(false);
}})();

// game 2: the reference wall scrolls inside its window (wheel or drag); the window's own scrollbar follows
(()=>{{
  const pn=document.querySelector('.g2ref'), inn=pn&&pn.querySelector('.g2rin'), th=document.querySelector('.g2rtrack i'); if(!inn) return;
  const VH=544, TH=536; let y=0, drag=null; const MIN=()=>Math.min(0,VH-inn.offsetHeight);
  const art=pn.closest('.art2'), sc=()=>parseFloat((art.style.transform.match(/scale\(([^)]+)\)/)||[0,1])[1]);
  const put=()=>{{ y=Math.max(MIN(),Math.min(0,y)); inn.style.transform=`translateY(${{y}}px)`;
    const h=Math.max(30,TH*VH/inn.offsetHeight); th.style.height=h+'px'; th.style.top=(MIN()?(TH-h)*y/MIN():0)+'px' }};
  pn.addEventListener('wheel',e=>{{ const m=MIN(), ny=y-e.deltaY*.6; if((ny>0&&y>=0)||(ny<m&&y<=m)) return; e.preventDefault(); e.stopPropagation(); y=ny; put() }},{{passive:false}});
  pn.addEventListener('pointerdown',e=>{{ drag={{py:e.clientY,y,m:0,id:e.pointerId}} }});
  pn.addEventListener('pointermove',e=>{{ if(!drag) return; const dy=(e.clientY-drag.py)/sc(); drag.m=Math.max(drag.m,Math.abs(dy)); if(drag.m>6){{ if(!pn.hasPointerCapture(drag.id)) pn.setPointerCapture(drag.id); y=drag.y+dy; put() }} }});
  const eat=ev=>{{ev.stopPropagation(); ev.preventDefault()}};   // a drag should not also open the photo under the finger
  const end=()=>{{ if(drag&&drag.m>6){{ pn.addEventListener('click',eat,true); setTimeout(()=>pn.removeEventListener('click',eat,true),0) }} drag=null }};
  pn.addEventListener('pointerup',end); pn.addEventListener('pointercancel',()=>{{drag=null}});
  addEventListener('resize',put); addEventListener('hashchange',()=>{{y=0;put()}}); put();
}})();

// game 2: the notepad. Press and drag down to pull in the next creature, drag up for the one before; it snaps when you let go.
(()=>{{
  const box=document.querySelector('.g2anim'); if(!box) return;
  const ims=[...box.querySelectorAll('img')], N=ims.length, H=304, thumb=document.querySelector('.g2thumb'), T0=700, TS=(902-T0)/(N-1);
  const art=box.closest('.art2'), sc=()=>parseFloat((art.style.transform.match(/scale\(([^)]+)\)/)||[0,1])[1]);
  let cur=0, drag=null, busy=false;
  const nb=d=>(cur+(d>0?1:-1)+N)%N;            // dragging down brings in the next one from above
  function lay(dy){{ ims.forEach((im,i)=>{{ im.classList.toggle('cur',i===cur); im.classList.remove('nb'); im.style.transform='' }});
    ims[cur].style.transform=`translateY(${{dy}}px)`;
    if(dy){{ const j=nb(dy); ims[j].classList.add('nb'); ims[j].style.transform=`translateY(${{dy>0?dy-H:dy+H}}px)` }} }}
  const setThumb=()=>{{ if(thumb) thumb.style.top=(T0+cur*TS)+'px' }};
  function go(dir,from){{ busy=true; const j=nb(dir), t0=performance.now(), a=from, b=dir>0?H:-H;
    (function k(n){{ const t=Math.min(1,(n-t0)/280), e=1-(1-t)**3; lay(a+(b-a)*e);
      if(t<1) requestAnimationFrame(k); else {{ cur=j; lay(0); setThumb(); busy=false }} }})(t0) }}
  function back(from){{ const t0=performance.now(); (function k(n){{ const t=Math.min(1,(n-t0)/200); lay(from*(1-t)**2); if(t<1) requestAnimationFrame(k) }})(t0) }}
  box.addEventListener('pointerdown',e=>{{ if(busy) return; e.preventDefault(); drag={{y:e.clientY,dy:0}}; box.setPointerCapture(e.pointerId) }});
  box.addEventListener('pointermove',e=>{{ if(!drag) return; drag.dy=Math.max(-H,Math.min(H,(e.clientY-drag.y)/sc())); lay(drag.dy) }});
  const end=()=>{{ if(!drag) return; const dy=drag.dy; drag=null; if(Math.abs(dy)>50) go(dy>0?1:-1,dy); else back(dy) }};
  box.addEventListener('pointerup',end); box.addEventListener('pointercancel',end);
  box.addEventListener('keydown',e=>{{ if(busy) return; if(e.key==='ArrowDown'){{e.preventDefault();go(1,0)}} else if(e.key==='ArrowUp'){{e.preventDefault();go(-1,0)}} }});
  addEventListener('hashchange',()=>{{ cur=0; lay(0); setThumb() }});
  lay(0); setThumb();
}})();

// game 2: the character sketches can be picked up and pulled apart to look at each one
(()=>{{
  const cards=[...document.querySelectorAll('.sketch')]; if(!cards.length) return;
  const art=cards[0].closest('.art2'); let z=20;
  const sc=()=>parseFloat((art.style.transform.match(/scale\(([^)]+)\)/)||[0,1])[1]);
  cards.forEach((c,i)=>{{
    c.style.zIndex=10+i; let dx=0, dy=0, drag=null;
    const put=(lift)=>{{c.style.transform=`translate(${{dx}}px,${{dy}}px)`+(lift?` rotate(${{lift}}deg) scale(1.04)`:'')}};
    c.addEventListener('pointerdown',e=>{{e.preventDefault(); drag={{x:e.clientX,y:e.clientY,dx,dy,tilt:(Math.random()<.5?-1:1)*2}};
      c.style.zIndex=++z; c.classList.add('lift'); c.setPointerCapture(e.pointerId); put(drag.tilt)}});
    c.addEventListener('pointermove',e=>{{if(!drag) return; const s=sc(); dx=drag.dx+(e.clientX-drag.x)/s; dy=drag.dy+(e.clientY-drag.y)/s; put(drag.tilt)}});
    const end=()=>{{if(!drag) return; drag=null; c.classList.remove('lift'); put(0)}};
    c.addEventListener('pointerup',end); c.addEventListener('pointercancel',end);
    c.addEventListener('dblclick',()=>{{dx=dy=0; put(0)}});              // double-click puts a card back where it was
    addEventListener('hashchange',()=>{{dx=dy=0; put(0)}});
  }});
}})();

// game 2: grab the film strip and pull it left — frames slide back into the canister and the ones off to the right come into view
(()=>{{
  const wrap=document.querySelector('.filmwrap'); if(!wrap) return;
  const pg=wrap.closest('.pg'), art=pg.querySelector('.art2'), moving=[...wrap.querySelectorAll('.filmmove')];
  const END={FL['x']+FL['w']};                                   // the film's right end, in page units
  let off=0, v=0, drag=null, raf=0;
  const sc=()=>parseFloat((art.style.transform.match(/scale\(([^)]+)\)/)||[0,1])[1]);
  const minOff=()=>Math.min(0,(960+innerWidth/2/sc())-END+20);
  const apply=()=>moving.forEach(e=>e.style.translate=`${{off}}px 0`);
  const clamp=x=>{{const m=minOff(); return x>0?x*.25:x<m?m+(x-m)*.25:x}};      // a little give past either end
  wrap.addEventListener('pointerdown',e=>{{drag={{x:e.clientX,o:off,t:performance.now()}}; v=0; wrap.setPointerCapture(e.pointerId); cancelAnimationFrame(raf)}});
  wrap.addEventListener('pointermove',e=>{{if(!drag) return; const now=performance.now(), nx=drag.o+(e.clientX-drag.x)/sc();
    v=(clamp(nx)-off)/Math.max(1,now-drag.t)*16; drag.t=now; off=clamp(nx); apply()}});
  const release=()=>{{if(!drag) return; drag=null;
    const step=()=>{{off+=v; v*=.92; const m=minOff(); if(off>0) off+=(0-off)*.2; if(off<m) off+=(m-off)*.2;
      apply(); if(Math.abs(v)>.1||off>.5||off<m-.5) raf=requestAnimationFrame(step)}};
    raf=requestAnimationFrame(step)}};
  wrap.addEventListener('pointerup',release); wrap.addEventListener('pointercancel',release);
  wrap.addEventListener('wheel',e=>{{}},{{passive:true}});
  addEventListener('hashchange',()=>{{off=0; v=0; apply()}});
}})();

// game 4: click an app icon and its two windows pop open out of it; another app's windows fold back into theirs. The desktop starts empty.
// The taskbar always runs the full width and sits on the bottom edge of the window, past the edges of the drawing.
(()=>{{
  const apps=[...document.querySelectorAll('.g4app')], wins=[...document.querySelectorAll('.g4w')], bar=document.querySelector('.g4bar'); if(!bar) return;
  const NAMES={{forest:'Forest',fungi:'Fungi',waters:'Waters'}}; let open=null;
  const vids=()=>document.querySelectorAll('.g4c video').forEach(v=>{{ const on=open&&v.closest('.g4c.on')&&location.hash==='#game'; if(on){{ v.preload='auto'; v.play().catch(()=>{{}}) }} else v.pause() }});
  const store=()=>{{ try{{ open?localStorage.setItem('jl:g4',open):localStorage.removeItem('jl:g4') }}catch(e){{}} }};
  const aim=btn=>wins.forEach(w=>{{ const bx=parseFloat(btn.style.left)+97, by=parseFloat(btn.style.top)+80;
    w.style.transformOrigin=`${{bx-parseFloat(w.style.left)}}px ${{by-parseFloat(w.style.top)}}px` }});
  function show(k){{
    const btn=apps.find(a=>a.dataset.app===k);
    if(open===k){{ apps.forEach(a=>a.classList.remove('sel')); wins.forEach(w=>w.classList.remove('open')); open=null; vids(); store(); return }}   // a second click puts them away
    const go=()=>{{ aim(btn); wins.forEach((w,i)=>{{ const cs=[...w.querySelectorAll('.g4c')]; let has=false;
        cs.forEach(c=>{{ const on=c.dataset.app===k; has=has||on; c.classList.toggle('on',on) }});
        w.querySelector('.g4ph').textContent=has?'':NAMES[k]+' \u00b7 page '+(i+1); setTimeout(()=>w.classList.add('open'),i*90) }}); open=k; vids(); store() }};
    apps.forEach(a=>a.classList.toggle('sel',a===btn));
    if(open){{ wins.forEach(w=>w.classList.remove('open')); setTimeout(go,260) }} else go();
  }}
  apps.forEach(a=>a.addEventListener('click',()=>show(a.dataset.app)));
  addEventListener('hashchange',()=>{{ open=null; apps.forEach(a=>a.classList.remove('sel')); wins.forEach(w=>w.classList.remove('open')); vids(); store() }});
  try{{ const k=localStorage.getItem('jl:g4'); if(k&&NAMES[k]&&location.hash==='#game') show(k) }}catch(e){{}}   // after a reload, reopen the app that was open
}})();

// game pages: scroll to slide from game 1 (the 3D calendar by the lake) to game 2, and back
(()=>{{
  const pg=document.getElementById('pg-game'); if(!pg) return;
  const art=pg.querySelector('.art2');
  const PAGES=[[...pg.querySelectorAll('.cal3d')],[...pg.querySelectorAll('.gp2')],[...pg.querySelectorAll('.gp3')],[...pg.querySelectorAll('.gp4')]];   // game 4: just the ground for now
  const N=PAGES.length-1, SPAN=1800; let target=0, cur=0, raf=0;
  const ease=t=>t<.5?2*t*t:1-(-2*t+2)**2/2;
  const width=()=>{{const s=parseFloat((art.style.transform.match(/scale\(([^)]+)\)/)||[0,1])[1]); return innerWidth/s+60}};
  // lake, grass and mushrooms stay put; each page slides in from the right over them
  function render(p){{const D=width(), k=Math.floor(Math.min(p,N-1e-9)), f=p-k, x=(k+ease(f))*D;
    PAGES.forEach((els,i)=>{{const off=i*D-x, vis=Math.abs(off)<D-1;
      els.forEach(e=>{{e.style.translate=off?`${{off}}px 0`:''; e.style.visibility=vis?'':'hidden'}})}})}}
  function tick(){{const d=target-cur; cur+=d*.12; if(Math.abs(d)<.0005) cur=target; render(cur); raf=cur!==target?requestAnimationFrame(tick):0}}
  const nudge=dp=>{{if(!pg.classList.contains('on'))return; target=Math.max(0,Math.min(N,target+dp)); __keep.set('game',target); if(!raf) raf=requestAnimationFrame(tick)}};
  pg.addEventListener('wheel',e=>{{e.preventDefault(); const k=e.deltaMode===1?40:e.deltaMode===2?800:1; nudge(e.deltaY*k/SPAN)}},{{passive:false}});
  let ty=null; pg.addEventListener('touchstart',e=>{{ty=e.touches[0].clientY}},{{passive:true}});
  pg.addEventListener('touchmove',e=>{{if(ty==null)return; const y=e.touches[0].clientY; nudge((ty-y)*2.2/SPAN); ty=y}},{{passive:true}});
  addEventListener('keydown',e=>{{if(!pg.classList.contains('on'))return; if(['ArrowDown','PageDown',' '].includes(e.key))nudge(.5); else if(['ArrowUp','PageUp'].includes(e.key))nudge(-.5)}});
  addEventListener('hashchange',()=>{{target=cur=0; __keep.set('game',0); render(0)}});
  if(location.hash==='#game'){{target=cur=Math.max(0,Math.min(N,+__keep.get('game')||0))}}
  render(cur);
}})();

// game page: the lake shimmers, and the grass and mushrooms are blown across the page until they drop into the water
(()=>{{
  const pg=document.getElementById('pg-game'), cv=pg&&pg.querySelector('canvas.lake'); if(!cv) return;
  const LAKE={{"f": "game1/lake.webp", "x": -94, "y": 625, "w": 2068, "h": 740, "top": [1080, 1083, 1064, 1048, 1033, 1020, 1008, 998, 989, 981, 974, 968, 963, 960, 957, 954, 951, 947, 942, 937, 932, 926, 921, 914, 905, 895, 884, 875, 868, 862, 857, 851, 848, 845, 842, 841, 840, 840, 840, 840, 840, 839, 839, 838, 836, 834, 831, 827, 822, 816, 811, 805, 799, 794, 790, 786, 782, 779, 776, 773, 771, 769, 768, 768, 768, 768, 769, 769, 768, 767, 766, 764, 764, 763, 760, 757, 753, 749, 746, 744, 741, 739, 737, 736, 734, 733, 733, 734, 734, 734, 735, 736, 737, 738, 739, 739, 739, 739, 739, 739, 738, 736, 735, 734, 734, 734, 735, 735, 736, 738, 740, 743, 747, 751, 756, 761, 766, 772, 778, 784, 791, 800, 810, 820, 832, 846, 864, 884, 910, 955], "step": 16}}, ctx=cv.getContext('2d'), img=new Image(); img.src=LAKE.f;
  const rip=pg.querySelector('.ripples'), items=[...pg.querySelectorAll('.gitem')];
  const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
  const shore=x=>{{const i=(x-LAKE.x)/LAKE.step, a=Math.max(0,Math.min(LAKE.top.length-1,Math.floor(i))), b=Math.min(LAKE.top.length-1,a+1), t=Math.max(0,Math.min(1,i-a)); return LAKE.top[a]*(1-t)+LAKE.top[b]*t}};
  // lake: drawn in thin bands, each nudged sideways by a slow travelling wave, plus a gentle rise and fall
  function drawLake(t){{
    if(!img.complete) return;
    ctx.clearRect(0,0,cv.width,cv.height);
    const H=LAKE.h, band=6, bob=Math.sin(t*.7)*3;
    for(let y=0;y<Math.min(H,cv.height-14);y+=band){{   // only the part above the bottom of the page is ever seen
      const dx=Math.sin(y*.035-t*1.6)*2.2+Math.sin(y*.011+t*.9)*1.6;
      ctx.drawImage(img,0,y,LAKE.w,band,dx,y+8+bob*(y/H),LAKE.w,band+.6);
    }}
  }}
  const rnd=(a,b)=>a+Math.random()*(b-a);
  const S=items.map(e=>{{const w=e.offsetWidth,h=e.offsetHeight; return {{e,w,h,x:+e.dataset.x+w/2,y:+e.dataset.y+h/2,
    vx:rnd(38,70),vy:rnd(14,26),ph:Math.random()*6.3,sp:rnd(.6,1.1),rot:0,spin:rnd(-12,12),state:'fly',k:0,
    mush:e.dataset.kind==='mush'}}}});
  function view(){{const a=pg.querySelector('.art2'), s=parseFloat((a.style.transform.match(/scale\(([^)]+)\)/)||[0,1])[1]); return {{l:960-innerWidth/2/s,r:960+innerWidth/2/s}}}}
  function respawn(o){{const v=view(); o.state='fly'; o.k=0; o.e.style.opacity='';
    if(Math.random()<.6){{o.x=v.l-o.w; o.y=rnd(-40,520)}} else {{o.x=rnd(v.l,v.r-500); o.y=-o.h}}
    o.vx=rnd(38,70); o.vy=rnd(14,26); o.spin=rnd(-12,12)}}
  function ripple(x,y,w){{const d=document.createElement('div'); d.className='ripple'; const W=w*.9;
    d.style.cssText=`left:${{x-W/2}}px;top:${{y-W*.14}}px;width:${{W}}px;height:${{W*.28}}px`; rip.appendChild(d);
    d.animate([{{transform:'scale(.3)',opacity:.9}},{{transform:'scale(1.6)',opacity:0}}],{{duration:1600,easing:'ease-out'}}).onfinish=()=>d.remove()}}
  let last=performance.now(), t0=last, lakeT=0;
  function frame(now){{
    requestAnimationFrame(frame);
    if(!pg.classList.contains('on')){{last=now; return}}
    const dt=Math.min(.05,(now-last)/1000), t=(now-t0)/1000; last=now;
    if(now-lakeT>=48){{ lakeT=now; drawLake(t) }}   // the water ripples slowly: about 20 redraws a second is plenty, and keeps the game pages light
    if(reduce) return;
    const v=view();
    S.forEach(o=>{{
      if(o.state==='fly'){{
        const gust=1+.5*Math.sin(t*.5+o.ph);                       // the wind comes and goes
        o.x+=o.vx*gust*dt; o.y+=(o.vy+Math.sin(t*1.7*o.sp+o.ph)*18)*dt;
        o.rot=Math.sin(t*1.3*o.sp+o.ph)*(o.mush?14:22)+o.spin*t*.2;
        if(o.y+o.h*.3>shore(o.x)+18){{o.state='sink'; o.k=0; ripple(o.x,shore(o.x)+30+(o.y-shore(o.x))*.2,o.w)}}
        else if(o.x-o.w>v.r+40) respawn(o);
      }}else{{
        o.k+=dt/1.4; o.y+=12*dt; o.x+=10*dt; o.rot+=Math.sin(t*4)*.3;
        o.e.style.opacity=Math.max(0,1-o.k);
        if(o.k>=1) respawn(o);
      }}
      const sc=o.state==='sink'?1-.35*o.k:1;
      o.e.style.transform=`translate(${{o.x-o.w/2}}px,${{o.y-o.h/2}}px) rotate(${{o.rot}}deg) scale(${{sc}})`;
    }});
  }}
  S.forEach(o=>{{o.e.style.transform=`translate(${{o.x-o.w/2}}px,${{o.y-o.h/2}}px)`}});
  img.onload=()=>drawLake(0); requestAnimationFrame(frame);
}})();

// film 4: the final film. The 720p H.264 copy only starts downloading once film 4 slides in,
// plays from a click (with sound), and pauses whenever you leave the page.
(()=>{{
  const v=document.getElementById('film-video'), scr=v&&v.closest('.screen'); if(!v) return;
  const play=scr.querySelector('.play');
  window.__film4=q=>{{
    if(q>.001&&!v.src){{ v.src='film4/becoming.mp4'; v.preload='metadata' }}
    if(q<.6&&!v.paused) v.pause();
  }};
  play.addEventListener('click',()=>{{ if(!v.src) v.src='film4/becoming.mp4'; scr.classList.add('playing'); v.controls=true; v.play().catch(()=>{{}}) }});
  v.addEventListener('ended',()=>{{scr.classList.remove('playing'); v.controls=false; v.load()}});
  addEventListener('hashchange',()=>{{ if(!v.paused) v.pause() }});
  ['wheel'].forEach(t=>scr.addEventListener(t,()=>{{}},{{passive:true}}));
}})();

// film 5: the drawing video plays by itself (muted) once the page has slid most of the way in, once through, and rests on the finished plan.
// Sliding away pauses it; coming back after it has left the screen starts it over.
(()=>{{
  const v=document.getElementById('draw-video'); if(!v) return; let gone=true;
  window.__filmD=q=>{{
    if(q>.85){{ if(gone){{ gone=false; v.preload='auto'; try{{v.currentTime=0}}catch(e){{}} }} if(v.paused&&!v.ended) v.play().catch(()=>{{}}) }}
    else {{ if(!v.paused) v.pause(); if(q<.02) gone=true }}
  }};
  addEventListener('hashchange',()=>{{ if(!v.paused) v.pause(); gone=true }});
}})();

// film 5: the bookcase. The blocks float about; drag one onto its matching opening and it drops in behind the frame.
// Pulling it out again works the same way. Every visit starts with them scattered.
(()=>{{
  const B=[...document.querySelectorAll('.f5blk')]; if(!B.length) return;
  const art=B[0].closest('.art2'), sc=()=>parseFloat((art.style.transform.match(/scale\(([^)]+)\)/)||[0,1])[1]);
  const put=(b,x,y)=>{{ b.style.left=x+'px'; b.style.top=y+'px' }};
  const seat=(b,anim)=>{{ if(anim){{ b.classList.add('snap'); setTimeout(()=>b.classList.remove('snap'),380) }} put(b,+b.dataset.cx,+b.dataset.cy); b.classList.add('in'); b.setAttribute('aria-label',b.getAttribute('aria-label').replace('drag it into the bookcase','in the bookcase; drag it out again')) }};
  try{{localStorage.removeItem('jl:f5in')}}catch(e){{}}   // every visit starts with the blocks scattered
  const scatter=()=>B.forEach(b=>{{ if(!b.classList.contains('in')&&b.offsetLeft==b.dataset.sx&&b.offsetTop==b.dataset.sy) return;
    b.classList.remove('in','drag'); put(b,+b.dataset.sx,+b.dataset.sy); b.setAttribute('aria-label',b.getAttribute('aria-label').replace('in the bookcase; drag it out again','drag it into the bookcase')) }});
  let seen=0;
  B.forEach(b=>{{
    let d=null;
    b.addEventListener('pointerdown',e=>{{ if(e.button!==0) return; e.preventDefault(); e.stopPropagation();
      d={{px:e.clientX,py:e.clientY,x:b.offsetLeft,y:b.offsetTop}}; b.classList.add('drag'); b.classList.remove('in'); b.setPointerCapture(e.pointerId) }});
    b.addEventListener('pointermove',e=>{{ if(!d) return; const k=sc(); put(b,d.x+(e.clientX-d.px)/k,d.y+(e.clientY-d.py)/k) }});
    const end=()=>{{ if(!d) return; d=null; b.classList.remove('drag');
      const dx=b.offsetLeft-b.dataset.cx, dy=b.offsetTop-b.dataset.cy;
      if(Math.hypot(dx,dy)<90) seat(b,true); else b.setAttribute('aria-label',b.getAttribute('aria-label').replace('in the bookcase; drag it out again','drag it into the bookcase'));
      }};
    b.addEventListener('pointerup',end); b.addEventListener('pointercancel',end);
    b.addEventListener('keydown',e=>{{ if(e.key!=='Enter'&&e.key!==' ') return; e.preventDefault();   // keyboard: Enter drops it in, or takes it back out
      if(b.classList.contains('in')){{ b.classList.remove('in'); b.classList.add('snap'); setTimeout(()=>b.classList.remove('snap'),380); put(b,+b.dataset.sx,+b.dataset.sy) }} else seat(b,true) }});
  }});
  const walls=[...document.querySelectorAll('#pg-film .wall')];
  window.__f5=q=>{{ walls.forEach(w=>{{ w.style.opacity=(1-q).toFixed(3) }});   // the page's own blocks stand in for the shared walls here
    if(q>.5) seen=1; else if(q===0&&seen){{ seen=0; scatter() }} }};          // once film 5 has gone off screen, the blocks fall back out
  addEventListener('hashchange',scatter);
}})();

// film 3: the folders. Clicking a document slides it up out of its folder, then brings it forward to the middle to read;
// clicking it again (or the dimmed background, or Esc) slides it back in.
(()=>{{
  const docs=[...document.querySelectorAll('.f3doc')], dim=document.querySelector('.f3dim'); if(!docs.length) return;
  let open=null, busy=false;
  const dB=document.querySelector('.docB'), SH=dB?[...dB.querySelectorAll('.bsh')]:[]; let order=SH.map((_,i)=>i);
  const stack=()=>{{ const out=dB.classList.contains('out');
    order.forEach((k,pos)=>{{ const e=SH[k]; e.style.zIndex=SH.length-pos;
      const o=out?Math.min(pos,5)*5:Math.min(pos,3)*25;           // in the folder the pages underneath show lower down; out on the desk, just a thin edge
      e.style.transform=`translate(${{out?o:0}}px,${{o}}px)` }}) }};
  function turn(){{ if(busy) return; busy=true; const k=order[0], e=SH[k];   // the top page slides off to the right, then tucks in under the rest
    e.style.transform='translate(118%,-6px) rotate(5deg)';
    setTimeout(()=>{{ order.push(order.shift()); e.style.zIndex=0; e.style.transition='transform .4s cubic-bezier(.3,.8,.3,1)'; stack(); setTimeout(()=>{{e.style.transition='';busy=false}},420) }},430) }}
  if(dB) stack();
  const geo=d=>{{ const x=d.offsetLeft, y=d.offsetTop, w=d.offsetWidth, h=d.offsetHeight, slot=+d.dataset.slot;
    const r=+d.dataset.rot||0, up=slot-(y+h)-14;                   // far enough that its bottom edge clears the folder in front
    return {{up, r, dx:960-(x+w/2), dy:330-(y+h/2)}} }};            // laid flat, actual size, in the open space above the folders
  function out(d){{ if(busy) return; busy=true; const g=geo(d), z=d.style.zIndex; d.dataset.z=z;
    d.animate([{{transform:`rotate(${{g.r}}deg)`}},{{transform:`translate(0,${{g.up}}px) rotate(${{g.r}}deg)`}}],{{duration:320,easing:'cubic-bezier(.4,0,.6,1)',fill:'forwards'}}).onfinish=()=>{{
      d.style.zIndex=50; d.classList.add('out'); dim.classList.add('on'); if(d===dB) stack();
      d.animate([{{transform:`translate(0,${{g.up}}px) rotate(${{g.r}}deg)`}},{{transform:`translate(${{g.dx}}px,${{g.dy}}px)`}}],{{duration:460,easing:'cubic-bezier(.2,.8,.3,1)',fill:'forwards'}}).onfinish=()=>{{busy=false}};
    }}; open=d; d.setAttribute('aria-label',d.getAttribute('aria-label').replace('pull it out of the folder','put it back')) }}
  function back(d,quick){{ if(!d) return; const g=geo(d);
    const done=()=>{{ d.getAnimations().forEach(a=>a.cancel()); d.style.zIndex=d.dataset.z; busy=false }};
    d.classList.remove('out'); dim.classList.remove('on'); open=null; if(d===dB){{ order=SH.map((_,i)=>i); stack() }} d.setAttribute('aria-label',d.getAttribute('aria-label').replace('put it back','pull it out of the folder'));
    if(quick){{ done(); return }} busy=true;
    d.animate([{{transform:`translate(${{g.dx}}px,${{g.dy}}px)`}},{{transform:`translate(0,${{g.up}}px) rotate(${{g.r}}deg)`}}],{{duration:380,easing:'cubic-bezier(.5,0,.7,1)',fill:'forwards'}}).onfinish=()=>{{
      d.style.zIndex=d.dataset.z;
      d.animate([{{transform:`translate(0,${{g.up}}px) rotate(${{g.r}}deg)`}},{{transform:`rotate(${{g.r}}deg)`}}],{{duration:300,easing:'cubic-bezier(.2,.8,.4,1)',fill:'forwards'}}).onfinish=done }} }}
  docs.forEach(d=>{{
    d.addEventListener('click',()=>{{ if(busy) return; if(open===d){{ if(d===dB) turn(); else back(d) }} else if(open){{ back(open,true); out(d) }} else out(d) }});
    d.addEventListener('keydown',e=>{{ if(e.key==='Enter'||e.key===' '){{ e.preventDefault(); d.click() }} }});
  }});
  dim.addEventListener('click',()=>{{ if(!busy&&open) back(open) }});
  addEventListener('keydown',e=>{{ if(e.key==='Escape'&&open&&!busy) back(open) }});
  addEventListener('hashchange',()=>{{ if(open) back(open,true) }});
  window.__f3close=()=>{{ if(open) back(open,true) }};
}})();

// film 3: the Schröder House model (Blender → glTF, Draco geometry decoded in the page). Press and drag to turn it.
(()=>{{
  const box=document.querySelector('.house3d'); if(!box) return;
  const cv=box.querySelector('canvas'), msg=box.querySelector('.hl'), W=770, H=462;
  const CDN='https://cdn.jsdelivr.net/npm/three@0.147.0/';
  const js=src=>new Promise((res,rej)=>{{const s=document.createElement('script'); s.src=src; s.onload=res; s.onerror=()=>rej(new Error(src.split('/').pop())); document.head.appendChild(s)}});
  let started=false, R=null;
  // Draco geometry is decoded off the main thread, in blob workers that load the decoder from the CDN
  const WSRC=`importScripts('${{CDN}}examples/js/libs/draco/draco_decoder.js');
const D=new Promise(r=>DracoDecoderModule({{onModuleLoaded:m=>r({{m}})}}));
onmessage=async e=>{{const d=(await D).m, {{id,buf,ids,types}}=e.data;
  const DT={{Float32Array:d.DT_FLOAT32,Int8Array:d.DT_INT8,Int16Array:d.DT_INT16,Int32Array:d.DT_INT32,Uint8Array:d.DT_UINT8,Uint16Array:d.DT_UINT16,Uint32Array:d.DT_UINT32}};
  try{{const dec=new d.Decoder(), arr=new Int8Array(buf), mesh=new d.Mesh(), db=new d.DecoderBuffer(); db.Init(arr,arr.byteLength);
    const st=dec.DecodeBufferToMesh(db,mesh); d.destroy(db); if(!st.ok()) throw new Error(st.error_msg());
    const attrs={{}}, tr=[];
    for(const name in ids){{const tn=types[name], Ty=self[tn], att=dec.GetAttributeByUniqueId(mesh,ids[name]); if(!att) continue;
      const nc=att.num_components(), nv=mesh.num_points()*nc, bl=nv*Ty.BYTES_PER_ELEMENT, p=d._malloc(bl);
      dec.GetAttributeDataArrayForAllPoints(mesh,att,DT[tn],bl,p); const a=new Ty(d.HEAPF32.buffer,p,nv).slice(); d._free(p);
      attrs[name]={{a,nc}}; tr.push(a.buffer)}}
    const ni=mesh.num_faces()*3, ib=ni*4, ip=d._malloc(ib); dec.GetTrianglesUInt32Array(mesh,ib,ip);
    const index=new Uint32Array(d.HEAPF32.buffer,ip,ni).slice(); d._free(ip); tr.push(index.buffer); d.destroy(mesh); d.destroy(dec);
    postMessage({{id,attrs,index}},tr)}}catch(err){{postMessage({{id,err:String(err)}})}}}};`;
  let pool=null, seq=0; const jobs={{}};
  const workers=()=>pool||(pool=Array.from({{length:Math.min(4,Math.max(2,(navigator.hardwareConcurrency||4)>>1))}},()=>{{
    const w=new Worker(URL.createObjectURL(new Blob([WSRC],{{type:'text/javascript'}})));
    w.onmessage=e=>{{const {{id,attrs,index,err}}=e.data, cb=jobs[id]; delete jobs[id]; const g=new THREE.BufferGeometry();
      if(err) console.warn('draco',err); else {{for(const n in attrs) g.setAttribute(n,new THREE.BufferAttribute(attrs[n].a,attrs[n].nc)); g.setIndex(new THREE.BufferAttribute(index,1))}}
      cb(g)}};
    return w}}));
  const DRACO={{preload(){{workers();return this}}, dispose(){{}},
    decodeDracoFile(buf,cb,ids,types){{const id=++seq, ws=workers(); jobs[id]=cb; ws[id%ws.length].postMessage({{id,buf,ids,types}})}}}};
  // the Blender 三渲二 look: two-step toon light; blue lines on every edge sharper than the object's own angle
  // (三渲二_描边, merged into one line mesh) and, where the object had 外轮廓 on, a blue outer contour
  const toon=T=>{{const g=new T.DataTexture(new Uint8Array([150,150,150,255,255,255,255,255]),2,1); g.minFilter=g.magFilter=T.NearestFilter; g.needsUpdate=true;
    const BLUE=new T.Color(0x181eb8);
    const ink=new T.ShaderMaterial({{side:T.BackSide,uniforms:{{c:{{value:BLUE}},w:{{value:.0018}}}},
      vertexShader:'uniform float w;void main(){{vec4 mv=modelViewMatrix*vec4(position,1.);vec3 n=normalize(normalMatrix*normal);mv.xyz+=n*w*-mv.z;gl_Position=projectionMatrix*mv;}}',
      fragmentShader:'uniform vec3 c;void main(){{gl_FragColor=vec4(c,1.);}}'}});
    const cache=new Map();
    const conv=mt=>{{if(cache.has(mt)) return cache.get(mt);
      const glass=(mt.transmission||0)>0||mt.opacity<1||/玻璃|glass/i.test(mt.name);
      const n=new T.MeshToonMaterial({{color:mt.color,map:mt.map||null,gradientMap:g,side:T.DoubleSide,transparent:glass,opacity:glass?Math.min(mt.opacity,.22):1,depthWrite:!glass,
        polygonOffset:true,polygonOffsetFactor:1,polygonOffsetUnits:1}});
      n.userData.glass=glass; cache.set(mt,n); return n}};
    const setting=o=>{{for(let p=o;p;p=p.parent) if(p.userData&&p.userData.tl_angle!=null) return p.userData; return null}};
    return (root,done)=>{{const list=[];
      root.traverse(o=>{{if(!o.isMesh) return; o.material=Array.isArray(o.material)?o.material.map(conv):conv(o.material);
        const s=setting(o); if(s&&o.geometry.attributes.position) list.push([o,s])}});
      root.updateMatrixWorld(true);
      const ec=new Map(), parts=[], v=new T.Vector3(); let n=0, i=0;
      (function step(){{const t=performance.now();
        while(i<list.length&&performance.now()-t<12){{const [o,s]=list[i++], key=o.geometry.uuid+'|'+s.tl_angle;
          let e=ec.get(key); if(!e){{e=new T.EdgesGeometry(o.geometry,s.tl_angle).attributes.position.array; ec.set(key,e)}}
          const a=new Float32Array(e.length);
          for(let k=0;k<e.length;k+=3){{v.set(e[k],e[k+1],e[k+2]).applyMatrix4(o.matrixWorld); a[k]=v.x; a[k+1]=v.y; a[k+2]=v.z}}
          parts.push(a); n+=a.length;
          if(s.tl_sil&&o.geometry.attributes.normal){{const h=new T.Mesh(o.geometry,ink); h.raycast=()=>{{}}; o.add(h)}}}}
        if(i<list.length) return setTimeout(step,0);
        const all=new Float32Array(n); let off=0; parts.forEach(p=>{{all.set(p,off); off+=p.length}});
        const lg=new T.LineSegmentsGeometry(); lg.setPositions(all);
        const lm=new T.LineMaterial({{color:BLUE,linewidth:1.4}}), ln=new T.LineSegments2(lg,lm); ln.raycast=()=>{{}};
        done(ln,lm)}})()}}}};
  function size(){{ if(!R) return; const s=box.getBoundingClientRect(); const dpr=Math.min(devicePixelRatio||1,1.5);   // the model box is big now: cap the pixel density
    R.r.setPixelRatio(dpr); R.r.setSize(Math.max(1,s.width),Math.max(1,s.height),false); if(R.lm) R.lm.resolution.set(Math.max(1,s.width),Math.max(1,s.height)); R.need=true }}
  function start(){{
    if(started) return; started=true;
    js(CDN+'build/three.min.js').then(()=>Promise.all([js(CDN+'examples/js/loaders/GLTFLoader.js'),js(CDN+'examples/js/controls/OrbitControls.js'),js(CDN+'examples/js/lines/LineSegmentsGeometry.js'),js(CDN+'examples/js/lines/LineMaterial.js')])).then(()=>js(CDN+'examples/js/lines/LineSegments2.js')).then(()=>{{
      const T=THREE, r=new T.WebGLRenderer({{canvas:cv,antialias:true,alpha:true}}); r.setClearColor(0,0);
      r.outputEncoding=T.sRGBEncoding; 
      const sc=new T.Scene(), cam=new T.PerspectiveCamera(28,W/H,.05,500);
      sc.add(new T.HemisphereLight(0xffffff,0xc2ccd4,.55)); const sun=new T.DirectionalLight(0xfff0dc,.85); sun.position.set(-8,16,7); sc.add(sun); sc.add(new T.AmbientLight(0xffffff,.15));
      const ctl=new T.OrbitControls(cam,cv); ctl.enableZoom=false; ctl.enablePan=false; ctl.enableDamping=true; ctl.dampingFactor=.08;
      ctl.autoRotate=true; ctl.autoRotateSpeed=1.2; ctl.minPolarAngle=.25; ctl.maxPolarAngle=1.45;
      ctl.addEventListener('start',()=>{{ctl.autoRotate=false}}); ctl.addEventListener('end',()=>{{clearTimeout(R.t); R.t=setTimeout(()=>ctl.autoRotate=true,4000)}});
      R={{r,sc,cam,ctl,need:true}}; size();
      const L=new T.GLTFLoader(); L.setDRACOLoader(DRACO);
      L.load('film3/house.wasm',g=>{{
        const m=g.scene;
        const bb=new T.Box3().setFromObject(m), c=bb.getCenter(new T.Vector3()), sz=bb.getSize(new T.Vector3());
        m.position.sub(c); sc.add(m);
        toon(T)(m,(ln,lm)=>{{R.lm=lm; sc.add(ln); size()}});
        const rad=sz.length()/2, dist=rad/Math.sin(cam.fov*Math.PI/360)*.6;   // a little closer: the house fills more of its box
        cam.position.set(dist*.62,dist*.48,dist*.62); ctl.target.set(0,-sz.y*.05,0); cam.near=dist/100; cam.far=dist*10; cam.updateProjectionMatrix(); ctl.update();
        msg.textContent=''; R.need=true;
      }},ev=>{{if(ev.total) msg.textContent=`unfolding the house… ${{Math.round(ev.loaded/ev.total*100)}}%`}},e=>{{msg.textContent='the 3D model could not load'}});
      let lastR=0; (function loop(now){{requestAnimationFrame(loop); const vis=box.style.visibility!=='hidden'&&box.closest('.pg').classList.contains('on');
        if(!vis||now-lastR<31) return; lastR=now; ctl.update(); r.render(sc,cam)}})(0);   // ~30 frames a second is plenty for a slow turn
      addEventListener('resize',size); new ResizeObserver(size).observe(box);
    }}).catch(e=>{{msg.textContent='the 3D model could not load ('+e.message+')'}});
  }}
  // load once film 3 starts coming into view
  new MutationObserver(()=>{{if(box.style.visibility!=='hidden') start(); size()}}).observe(box,{{attributes:true,attributeFilter:['style']}});
  ['wheel','touchstart','touchmove'].forEach(t=>box.addEventListener(t,e=>{{if(t!=='wheel') e.stopPropagation()}},{{passive:true}}));
}})();

// film 3: click a frame and its drawing or photo grows out of the frame to fill the screen; click / Esc to put it back
(()=>{{
  const lb=document.getElementById('lb'), IM=lb.querySelector('img'), VD=lb.querySelector('video'); let img=IM, from=null, open=false;
  const use=v=>{{ img=v?VD:IM; IM.hidden=!!v; VD.hidden=!v; if(!v) VD.pause() }};
  const fit=(fw,fh)=>{{const m=Math.min(innerWidth,innerHeight)*.05, s=Math.min((innerWidth-2*m)/fw,(innerHeight-2*m)/fh); return {{s,x:(innerWidth-fw*s)/2,y:(innerHeight-fh*s)/2}}}};
  function show(svg){{
    use(false); const fw=+svg.dataset.fw, fh=+svg.dataset.fh, im=svg.querySelector('image').getBoundingClientRect();
    img.src=svg.dataset.full; img.style.width=fw+'px'; img.style.height=fh+'px';
    const s0=Math.max(im.width/fw,im.height/fh); from=`translate(${{im.left+(im.width-fw*s0)/2}}px,${{im.top+(im.height-fh*s0)/2}}px) scale(${{s0}})`;
    img.style.transition='none'; img.style.transform=from; img.style.opacity='.6'; lb.classList.add('on'); open=true; img.offsetWidth;
    const t=fit(fw,fh); img.style.transition=''; img.style.opacity='1'; img.style.transform=`translate(${{t.x}}px,${{t.y}}px) scale(${{t.s}})`;
  }}
  function hide(){{ if(!open) return; open=false; img.style.transform=from; img.style.opacity='.6'; setTimeout(()=>{{ lb.classList.remove('on'); VD.pause() }},420) }}
  document.querySelectorAll('svg.frame').forEach(s=>s.addEventListener('click',()=>show(s)));
  // game 3: photos in the DISPLAY window open the same way
  window.__lbOpen=(d,r)=>{{
    const fw=+d.dataset.fw, fh=+d.dataset.fh; use(!!d.dataset.vid);
    if(d.dataset.vid){{ if(!VD.src.endsWith(d.dataset.vid)) VD.src=d.dataset.vid; VD.poster=d.dataset.full; VD.currentTime=0; VD.play().catch(()=>{{}}) }} else img.src=d.dataset.full; img.style.width=fw+'px'; img.style.height=fh+'px';
    const s0=Math.max(r.width/fw,r.height/fh); from=`translate(${{r.left+(r.width-fw*s0)/2}}px,${{r.top+(r.height-fh*s0)/2}}px) scale(${{s0}})`;
    img.style.transition='none'; img.style.transform=from; img.style.opacity='.6'; lb.classList.add('on'); open=true; img.offsetWidth;
    const t=fit(fw,fh); img.style.transition=''; img.style.opacity='1'; img.style.transform=`translate(${{t.x}}px,${{t.y}}px) scale(${{t.s}})`}};
  
  lb.addEventListener('click',hide); addEventListener('keydown',e=>{{if(e.key==='Escape')hide()}});
  lb.addEventListener('wheel',e=>{{e.preventDefault(); e.stopPropagation()}},{{passive:false}});
  addEventListener('resize',()=>{{if(open){{const t=fit(+img.style.width.slice(0,-2),+img.style.height.slice(0,-2)); img.style.transform=`translate(${{t.x}}px,${{t.y}}px) scale(${{t.s}})`}}}});
}})();

// film 3: the imagination frame. Click its upper half for the page before, its lower half for the next one.
// The old page dissolves and drifts away (up when going on, down when going back), the new one surfaces out of a blur; the bubbles give a little puff.
(()=>{{
  const box=document.querySelector('.dreambox'); if(!box) return;
  const pages=[...box.querySelectorAll('.dpage')], num=box.querySelector('.dnum'), bubs=[...document.querySelectorAll('.dream.bub')];
  let cur=0, busy=false;
  const anim=(ms,f)=>new Promise(res=>{{const t0=performance.now(); (function k(n){{const t=Math.min(1,(n-t0)/ms); f(t); t<1?requestAnimationFrame(k):res()}})(t0)}});
  const ease=t=>t<.5?2*t*t:1-(-2*t+2)**2/2;
  async function go(d){{ const j=cur+d; if(busy||j<0||j>=pages.length) return; busy=true;
    const a=pages[cur], b=pages[j]; b.classList.add('on');
    bubs.forEach((o,i)=>o.animate([{{scale:1}},{{scale:1.12}},{{scale:1}}],{{duration:520,delay:i*90,easing:'ease-out'}}));
    await anim(760,t=>{{ const e=ease(t);
      a.style.opacity=String(1-e); a.style.filter=`blur(${{(e*10).toFixed(1)}}px)`; a.style.transform=`translateY(${{(-d*e*60).toFixed(1)}}px) scale(${{(1-.04*e).toFixed(3)}})`;
      b.style.opacity=String(e); b.style.filter=`blur(${{((1-e)*10).toFixed(1)}}px)`; b.style.transform=`translateY(${{(d*(1-e)*60).toFixed(1)}}px) scale(${{(1.04-.04*e).toFixed(3)}})`; }});
    a.classList.remove('on'); [a,b].forEach(o=>{{o.style.opacity='';o.style.filter='';o.style.transform=''}});
    cur=j; num.textContent=`${{cur+1}} / ${{pages.length}}`; box.querySelector('.up').style.opacity=cur?'':'.12'; box.querySelector('.dn').style.opacity=cur<pages.length-1?'':'.12'; busy=false }}
  box.addEventListener('click',e=>{{ const r=box.getBoundingClientRect(); go(e.clientY<r.top+r.height/2?-1:1) }});
  box.querySelector('.up').style.opacity='.12';
}})();

// film 3 frames: hand-drawn outlines that boil (redrawn ~10×/s) and whose wobble keeps travelling round the frame
(()=>{{
  const pgF=document.getElementById('pg-film'), frames=[...pgF.querySelectorAll('svg.frame, svg.frame4, svg.dream')]; if(!frames.length) return;
  const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
  const F=frames.map((s,i)=>{{
    const w=+s.dataset.w, h=+s.dataset.h, r=+(s.dataset.r||10), P=2*(w+h)-8*r+2*Math.PI*r;
    const waves=(r>w/3?[[1.2,60],[.6,24]]:[[1.6,150],[.75,60],[.25,26]]).map(([a,l])=>({{a,k:Math.max(1,Math.round(P/l)),ph:Math.random()*6.28}}));
    return {{s,w,h,r,P,waves,ink:s.querySelector('.ink'),clip:s.querySelector('.clip'),seed:i*13.7}};
  }});
  // point and outward normal at distance d along a rounded-rect perimeter (clockwise from top-left)
  function at(f,d){{
    const {{w,h,r}}=f, segs=[w-2*r,Math.PI*r/2,h-2*r,Math.PI*r/2,w-2*r,Math.PI*r/2,h-2*r,Math.PI*r/2];
    d=((d%f.P)+f.P)%f.P; let i=0; while(d>segs[i]){{d-=segs[i]; i=(i+1)%8}}
    const arc=(cx,cy,a0)=>{{const a=a0+d/r; return [cx+Math.cos(a)*r,cy+Math.sin(a)*r,Math.cos(a),Math.sin(a)]}};
    switch(i){{case 0:return [r+d,0,0,-1]; case 1:return arc(w-r,r,-Math.PI/2); case 2:return [w,r+d,1,0]; case 3:return arc(w-r,h-r,0);
      case 4:return [w-r-d,h,0,1]; case 5:return arc(r,h-r,Math.PI/2); case 6:return [0,h-r-d,-1,0]; default:return arc(r,r,Math.PI)}}
  }}
  function draw(f,t,boil){{
    const N=Math.round(f.P/7); let dd='';
    for(let j=0;j<N;j++){{
      const d=j/N*f.P, u=d/f.P*6.2832;
      let o=0; f.waves.forEach((v,q)=>{{o+=v.a*Math.sin(v.k*u - t*(q?.9:.4) + v.ph + boil*(q+1)*1.7)}});   // wobble rolls round the frame
      const [x,y,nx,ny]=at(f,d); dd+=(j?'L':'M')+(x+nx*o).toFixed(1)+' '+(y+ny*o).toFixed(1);
    }}
    dd+='Z'; f.ink.setAttribute('d',dd); f.clip.setAttribute('d',dd);
  }}
  let last=-1, boil=0;
  F.forEach(f=>draw(f,0,0));
  if(reduce) return;
  (function tick(now){{
    if(pgF.classList.contains('on') && now-last>220){{ last=now; boil=(boil+1)%3; F.forEach(f=>{{if(f.s.style.visibility!=='hidden') draw(f,now/1000,boil)}}) }}
    requestAnimationFrame(tick);
  }})(0);
}})();

// film pages: the red partition walls slide back and forth along their length, like the Schröder house's movable walls.
// Each wall gets a track that is kept clear of every other wall's whole track, so they can never touch.
(()=>{{
  const pgF=document.getElementById('pg-film'), walls=[...pgF.querySelectorAll('.wall')];
  if(!walls.length||matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  const GAP=24, MAX=240, B={{x0:-160,x1:2080,y0:-80,y1:1160}};
  const R=walls.map(e=>({{e,x:e.offsetLeft,y:e.offsetTop,w:e.offsetWidth,h:e.offsetHeight}}));
  const hit=(a,b)=>a.x<b.x+b.w+GAP&&b.x<a.x+a.w+GAP&&a.y<b.y+b.h+GAP&&b.y<a.y+a.h+GAP;
  const swept=[];                                         // area each wall may ever occupy
  R.forEach((r,i)=>{{
    r.hz=r.w>=r.h;
    const obst=R.map((o,j)=>j<i?swept[j]:j>i?o:null).filter(Boolean);
    const free=dir=>{{let d=0; while(d<MAX){{const t={{...r,x:r.x+(r.hz?dir*(d+4):0),y:r.y+(r.hz?0:dir*(d+4))}};
      if(t.x<B.x0||t.x+t.w>B.x1||t.y<B.y0||t.y+t.h>B.y1||obst.some(o=>hit(t,o)))break; d+=4}} return d}};
    r.lo=-free(-1); r.hi=free(1);
    swept[i]=r.hz?{{x:r.x+r.lo,y:r.y,w:r.w+r.hi-r.lo,h:r.h}}:{{x:r.x,y:r.y+r.lo,w:r.w,h:r.h+r.hi-r.lo}};
    r.T=7+i*1.3; r.ph=i*.37;                                // seconds per cycle and a phase offset
  }});
  // slide – hold – slide back – hold, with eased starts and stops
  const wave=t=>{{t=((t%1)+1)%1; const s=x=>x*x*(3-2*x);
    return t<.35?s(t/.35):t<.5?1:t<.85?1-s((t-.5)/.35):0}};
  const t0=performance.now();
  (function tick(now){{
    if(pgF.classList.contains('on')){{
      const t=(now-t0)/1000;
      R.forEach(r=>{{const v=r.lo+(r.hi-r.lo)*wave(t/r.T+r.ph), home=-r.lo/(r.hi-r.lo||1);
        const d=v; r.e.style.translate=r.hz?`${{d}}px 0`:`0 ${{d}}px`}});
    }}
    requestAnimationFrame(tick);
  }})(t0);
  window.__walls=R.map(r=>({{lo:r.lo,hi:r.hi,hz:r.hz}}));
}})();

// film 2 script: one card per chapter (long chapters run onto "cont." cards); click or Enter the front card
// and it slides out and tucks in at the back of the deck
(async()=>{{
  const deck=document.querySelector('.deck'); if(!deck) return;
  const CH=JSON.parse(document.getElementById('script-data').textContent);
  try{{await Promise.all([document.fonts.load('25px "EB Garamond"'),document.fonts.load('500 25px "EB Garamond"')]); await document.fonts.ready}}catch(e){{}}
  const mk=()=>{{const c=document.createElement('div'); c.className='card'; deck.appendChild(c); return c}};
  const para=(c,t,cls)=>{{const el=document.createElement('p'); el.textContent=t; if(cls)el.className=cls; c.appendChild(el); return el}};
  const fits=c=>c.scrollHeight<=c.clientHeight;
  const cards=[];
  CH.forEach(ch=>{{                                   // one card per chapter; tighten spacing, then type, until it fits
    const c=mk(); para(c,'Script — First Draft'); para(c,ch.h,'h'); ch.p.forEach(t=>para(c,t)); cards.push(c);
    for(const [fs,lh,gap] of [[25,27,20],[25,27,13],[25,26.5,9],[24,25.5,9],[23,24.5,8],[22,23.5,7],[21,22.5,6],[20,21.5,6]]){{
      c.style.fontSize=fs+'px'; c.style.lineHeight=lh+'px'; c.style.setProperty('--gap',gap+'px'); if(fits(c)) break;
    }}
  }});
  const N=cards.length, STEP=25, SHOW=4;             // four cards visible in the stack, like the PSD
  cards.forEach((c,i)=>{{
    const n=document.createElement('span'); n.className='pg-no'; n.textContent=`${{i+1}} / ${{N}}`; c.appendChild(n);
    c.setAttribute('role','button'); c.setAttribute('aria-label',`Script card ${{i+1}} of ${{N}}, show next`);
  }});
  let order=cards.map((_,i)=>i), busy=false;
  const y=slot=>Math.min(slot,SHOW-1)*STEP;
  const place=()=>order.forEach((ci,slot)=>{{const c=cards[ci]; c.style.zIndex=N-slot; c.style.transform=`translateY(${{y(slot)}}px)`;
    c.style.setProperty('--dim',1-Math.min(slot,SHOW-1)*.035); c.style.visibility=slot<SHOW?'':'hidden';
    c.style.pointerEvents=slot===0?'auto':'none'; c.tabIndex=slot===0?0:-1; c.setAttribute('aria-hidden',slot?'true':'false')}});
  place();
  const settle=slot0=>order.forEach((ci,slot)=>{{if(ci===slot0)return; const c=cards[ci]; c.style.zIndex=N-slot; c.style.transitionDelay='.18s';
      c.style.transform=`translateY(${{y(slot)}}px)`; c.style.setProperty('--dim',1-Math.min(slot,SHOW-1)*.035); c.style.visibility=slot<SHOW?'':'hidden'}});
  const OUT=back=>[{{transform:'translateY(0)'}},{{transform:'translate(46%,-30px) rotate(5deg)',offset:.45}},
                   {{transform:`translate(10%,${{back-10}}px) rotate(2deg)`,offset:.75}},{{transform:`translateY(${{back}}px)`}}];
  async function flip(dir){{                          // dir 1: front card goes to the back; dir -1: back card comes to the front
    if(busy) return; busy=true;
    const back=y(N-1); let card, a;
    if(dir>0){{
      card=cards[order[0]]; order.push(order.shift());
      a=card.animate(OUT(back),{{duration:820,easing:'cubic-bezier(.4,0,.2,1)'}});
      setTimeout(()=>{{card.style.zIndex=0}},420); settle(card&&order[N-1]);
    }}else{{
      card=cards[order[N-1]]; order.unshift(order.pop()); card.style.visibility='';
      a=card.animate(OUT(back).reverse().map(k=>(k.offset!=null?{{...k,offset:1-k.offset}}:k)),{{duration:820,easing:'cubic-bezier(.4,0,.2,1)'}});
      setTimeout(()=>{{card.style.zIndex=N+1}},400); settle(order[0]);
    }}
    await a.finished; cards.forEach(c=>c.style.transitionDelay=''); place(); cards[order[0]].focus({{preventScroll:true}}); busy=false;
  }}
  const half=(c,e)=>{{const r=c.getBoundingClientRect(); return e.clientY<r.top+r.height/2?-1:1}};
  cards.forEach(c=>{{
    c.addEventListener('click',e=>flip(half(c,e)));
    c.addEventListener('mousemove',e=>{{c.style.cursor=half(c,e)<0?'n-resize':'s-resize'}});
    c.addEventListener('keydown',e=>{{if(['Enter','ArrowRight'].includes(e.key)){{e.preventDefault(); flip(1)}} else if(e.key==='ArrowLeft'){{e.preventDefault(); flip(-1)}}}});
  }});
}})();

// header: the lettering and the two octopus stickers drift gently, each on its own slow rhythm
(()=>{{
  const F={{8:[6,-6,0,0],9:[5.5,-5,1,0],10:[6.5,-4,-1,0],11:[7,-5,0,0],12:[7,-5,0,0],15:[6,-4,1,0],16:[5,-7,0,0],21:[8,-4,0,0],
           14:[4.5,-9,0,1.6],20:[5.2,-10,0,-1.8]}};      // layer: [seconds, lift px, sideways px, tilt deg]
  Object.entries(F).forEach(([n,[t,dy,dx,dr]],i)=>document.querySelectorAll(`[data-g="L${{n}}"]`).forEach(e=>{{
    e.classList.add('drift'); e.style.setProperty('--t',t+'s'); e.style.setProperty('--d',(-i*.83)+'s');
    e.style.setProperty('--dy',dy+'px'); e.style.setProperty('--dx',dx+'px'); e.style.setProperty('--dr',dr+'deg')}}));
}})();

// film 1 → film 2, driven by the scroll wheel: scroll slowly and the octopus walks in and pushes the calendar
// off to the left at the same pace; stop and it stops; scroll back up and it backs the calendar in again
(()=>{{
  const pgF=document.getElementById('pg-film'), sheet=document.querySelector('.sheet'), octo=document.getElementById('octo'),
        octoB=document.getElementById('octo-back'), art=pgF.querySelector('.art2'), hit=document.querySelector('.sheet-hit');
  const parts=[...sheet.querySelectorAll('.ly')], PAGES=['.fb','.f2','.f3','.f5n','.f5d','.f4'].map(s=>[...pgF.querySelectorAll(s)]);   // the pages that follow the calendar, in order
  const EDGE=1365, OX=1334, OW=288;
  const SPAN=2600;                                   // wheel distance (px of deltaY) for the whole push
  const IN=.22;                                      // share of the scroll spent walking in to the calendar
  let target=0, cur=0, last=0, phase=0, amp=0, raf=0;
  const scale=()=>parseFloat((art.style.transform.match(/scale\(([^)]+)\)/)||[0,1])[1]);
  const viewL=()=>960-innerWidth/2/scale(), viewR=()=>1920-viewL();
  const ease=t=>t<.5?2*t*t:1-(-2*t+2)**2/2;
  function render(P){{
    const p=Math.min(P,1), s=Math.max(0,P-1);           // 0–1: octopus pushes film 1 away · then each step pans to the next page
    const start=viewR()+30, dist=Math.max(EDGE-viewL()+OW+80, viewR()-viewL()+60);   // page 2 rides in from the right, one screen behind
    const D2=viewR()-viewL()+60, S=Math.floor(s)+ease(s-Math.floor(s));
    let ox, dx=0;
    if(p<IN) ox=start+(OX-start)*(1-(1-p/IN)**2);          // walking in, slowing as it reaches the calendar
    else {{ const q=(p-IN)/(1-IN); dx=-dist*(q*.6+ease(q)*.4); ox=OX+dx }}
    const tilt=p<IN?0:-1.2*Math.min(1,(p-IN)/.08);
    PAGES.forEach((els,j)=>{{
      const x=p<1?(j===0?dist+dx:Infinity):(j-S)*D2;
      const vis=p<1?(j===0&&p>IN):Math.abs(x)<D2-1;
      els.forEach(e=>{{e.style.translate=isFinite(x)?`${{x}}px 0`:''; e.style.visibility=vis?'':'hidden'}});
      if(j===PAGES.length-1) window.__film4&&window.__film4(vis?1-Math.min(1,Math.abs(x)/D2):0);
      if(j===PAGES.length-2) window.__filmD&&window.__filmD(vis?1-Math.min(1,Math.abs(x)/D2):0);
      if(j===1&&Math.abs(x)>40) window.__f3close&&window.__f3close();
      if(j===3) window.__f5&&window.__f5(vis?1-Math.min(1,Math.abs(x)/D2):0);   // sliding away from the folders puts any open document back
    }});
    parts.forEach(e=>{{e.style.translate=dx?`${{dx}}px 0`:''; e.style.rotate=tilt?`${{tilt}}deg`:''; e.style.visibility=p<.999?'':'hidden'}});
    const bob=Math.abs(Math.sin(phase))*5*amp, rot=(p<IN?0:-4)+Math.sin(phase)*2*amp;
    octo.style.transform=octoB.style.transform=`translate(${{ox-OX}}px,${{-bob}}px) rotate(${{rot}}deg)`;
    const vis=p>0.001&&p<.999?'inherit':'hidden'; octo.style.visibility=octoB.style.visibility=vis;
    hit.style.pointerEvents=p>0.001?'none':''; if(p>0.001) sheet.classList.remove('sway');
  }}
  function tick(){{
    const d=target-cur; cur+=d*.12; if(Math.abs(d)<.0005) cur=target;
    const v=cur-last; last=cur;
    phase+=Math.abs(v)*90;                            // legs move with the distance covered
    amp+=((Math.min(1,Math.abs(v)*400))-amp)*.15;     // and settle when the scrolling stops
    render(cur);
    raf=(cur!==target||amp>.01)?requestAnimationFrame(tick):0;
  }}
  const nudge=dp=>{{if(!pgF.classList.contains('on'))return; target=Math.max(0,Math.min(PAGES.length,target+dp)); __keep.set('film',target); if(!raf) raf=requestAnimationFrame(tick)}};
  pgF.addEventListener('wheel',e=>{{e.preventDefault(); const k=e.deltaMode===1?40:e.deltaMode===2?800:1; nudge(e.deltaY*k/SPAN)}},{{passive:false}});
  let ty=null; pgF.addEventListener('touchstart',e=>{{ty=e.touches[0].clientY}},{{passive:true}});
  pgF.addEventListener('touchmove',e=>{{if(ty==null)return; const y=e.touches[0].clientY; nudge((ty-y)*2.2/SPAN); ty=y}},{{passive:true}});
  pgF.addEventListener('touchend',()=>{{ty=null}});
  addEventListener('keydown',e=>{{if(['ArrowDown','PageDown',' '].includes(e.key))nudge(.25); else if(['ArrowUp','PageUp'].includes(e.key))nudge(-.25)}});
  addEventListener('hashchange',()=>{{target=cur=last=0; amp=0; __keep.set('film',0); render(0)}});
  if(location.hash==='#film'){{target=cur=last=Math.max(0,Math.min(PAGES.length,+__keep.get('film')||0))}}
  render(cur);
}})();

// film calendar: the whole sheet sways gently from its top edge while the pointer is over it, and settles when it leaves
(()=>{{
  const sheet=document.querySelector('.sheet'), hit=document.querySelector('.sheet-hit'); if(!sheet||!hit) return;
  if(matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  let over=false;
  hit.addEventListener('pointerenter',()=>{{over=true; sheet.classList.add('sway')}});
  hit.addEventListener('pointerleave',()=>{{over=false}});
  sheet.addEventListener('animationiteration',()=>{{if(!over) sheet.classList.remove('sway')}});
}})();

// cat: click and it charges into the plan model, then the house model, then pads home
(()=>{{
  const cat=document.getElementById('cat'), art=document.getElementById('art');
  const models={{plan:document.getElementById('plan'), house:document.getElementById('house')}};
  if(!cat) return;
  const W=cat.offsetWidth, H=cat.offsetHeight, X0=cat.offsetLeft+W/2, Y0=cat.offsetTop+H/2;
  const FACE=143, HEAD=195;                 // the drawing faces ~143° (down-left); nose is ~195px from its centre
  const HITS=[{{m:'plan', x:704, y:981}}, {{m:'house', x:361, y:510}}];
  const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
  let x=X0, y=Y0, rot=0, busy=false;
  const put=(bx=0,by=0,br=0)=>{{cat.style.transform=`translate(${{x-X0+bx}}px,${{y-Y0+by}}px) rotate(${{rot+br}}deg)`}};
  const tween=(ms,f)=>new Promise(res=>{{const t0=performance.now();
    const k=now=>{{const t=Math.min(1,(now-t0)/ms); f(t); t<1?requestAnimationFrame(k):res()}}; requestAnimationFrame(k)}});
  const wait=ms=>new Promise(r=>setTimeout(r,ms));
  const ang=d=>((d+540)%360)-180;
  async function turnTo(deg,ms=220){{const r0=rot, d=ang(deg-FACE-r0); await tween(ms,t=>{{rot=r0+d*(1-(1-t)**3); put()}})}}
  async function run(tx,ty,ms,ease,gait){{const x0=x,y0=y; await tween(ms,t=>{{const e=ease(t); x=x0+(tx-x0)*e; y=y0+(ty-y0)*e;
    const s=Math.sin(t*ms/1000*Math.PI*2*gait); put(0,-Math.abs(s)*7,s*3)}}); put()}}
  function knock(el,dx,dy,spin){{                         // damped spring: jolt away, wobble, settle back
    const t0=performance.now(); const k=now=>{{const t=(now-t0)/1000, a=Math.exp(-4.5*t)*Math.sin(17*t);
      el.style.transform=`translate(${{dx*a}}px,${{dy*a}}px) rotate(${{spin*a}}deg)`; t<1.6?requestAnimationFrame(k):el.style.transform=''}};
    requestAnimationFrame(k)}}
  // impact splash: the four hand-drawn frames played in order, spikes pointing the way the cat hit
  const HIT=[{{f:'layers/hit1.png',w:318,h:191,ax:129,ay:99,ms:70}},{{f:'layers/hit2.png',w:565,h:367,ax:202,ay:181,ms:110}},
             {{f:'layers/hit3.png',w:466,h:378,ax:127,ay:187,ms:100}},{{f:'layers/hit4.png',w:442,h:384,ax:185,ay:192,ms:130}}];
  HIT.forEach(h=>{{const i=new Image(); i.src=h.f}});
  async function bang(px,py,deg){{
    const S=.36, box=document.createElement('div'), img=document.createElement('img');
    box.className='bang'; box.style.cssText=`left:${{px}}px;top:${{py}}px;width:0;height:0;transform:rotate(${{deg}}deg)`;
    img.alt=''; img.style.cssText='position:absolute;max-width:none;opacity:.5;mix-blend-mode:multiply'; box.appendChild(img); art.appendChild(box);
    px+=Math.cos(deg*Math.PI/180)*22; py+=Math.sin(deg*Math.PI/180)*22; box.style.left=px+'px'; box.style.top=py+'px';
    for(const h of HIT){{img.src=h.f; Object.assign(img.style,{{width:h.w*S+'px',height:h.h*S+'px',left:-h.ax*S+'px',top:-h.ay*S+'px'}}); await wait(h.ms)}}
    await tween(160,t=>img.style.opacity=.5*(1-t)); box.remove();
  }}
  async function hit(h){{
    const dx=h.x-x, dy=h.y-y, d=Math.hypot(dx,dy), ux=dx/d, uy=dy/d, deg=Math.atan2(uy,ux)*180/Math.PI;
    await turnTo(deg);
    await wait(120); await tween(160,t=>put(-ux*14*Math.sin(t*Math.PI),-uy*14*Math.sin(t*Math.PI)));   // wind up
    await run(h.x-ux*HEAD, h.y-uy*HEAD, Math.max(380,d*.55), t=>t*t, 3.2);                              // charge
    const el=models[h.m], side=Math.sign(ux*(el.offsetTop+el.offsetHeight/2-h.y)-uy*(el.offsetLeft+el.offsetWidth/2-h.x))||1;
    knock(el,ux*34,uy*34,-side*5); bang(h.x,h.y,deg);
    await run(x-ux*70, y-uy*70, 260, t=>1-(1-t)**2, 0);                                                // bounce off
    await tween(380,t=>put(0,0,Math.sin(t*Math.PI*4)*7*(1-t)));                                         // dizzy head shake
  }}
  async function go(){{
    if(busy) return; busy=true; cat.classList.add('busy'); cat.style.zIndex=55;
    if(reduce){{HITS.forEach(h=>{{const el=models[h.m]; knock(el,-8,4,2)}}); await wait(600)}}
    else{{
      for(const h of HITS) await hit(h);
      const dx=X0-x, dy=Y0-y; await turnTo(Math.atan2(dy,dx)*180/Math.PI,300);
      await run(X0,Y0,Math.max(500,Math.hypot(dx,dy)*1.1),t=>t<.5?2*t*t:1-(-2*t+2)**2/2,2.2);
      const r0=rot, dr=ang(-r0); await tween(350,t=>{{rot=r0+dr*(1-(1-t)**3); put()}}); rot=0; put();
    }}
    busy=false; cat.classList.remove('busy');
  }}
  cat.addEventListener('click',go);
}})();

// fly: click and it buzzes all over the page, then lands somewhere new
(()=>{{
  const fly=document.getElementById('fly'); if(!fly) return;
  const W=fly.offsetWidth, H=fly.offsetHeight, X0=fly.offsetLeft+W/2, Y0=fly.offsetTop+H/2;
  const FACE=200;                       // the drawing's head points about 200° (left, a bit up)
  let x=X0, y=Y0, rot=0, flying=false, raf=0;
  const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
  const view=()=>{{const s=Math.min(innerWidth/1920,innerHeight/1080), hw=innerWidth/2/s, hh=innerHeight/2/s, m=50;
    return {{x0:960-hw+m, x1:960+hw-m, y0:540-hh+m, y1:540+hh-m}}}};
  const put=(jx=0,jy=0)=>{{fly.style.transform=`translate(${{x-X0+jx}}px,${{y-Y0+jy}}px) rotate(${{rot}}deg)`}};
  const rnd=(a,b)=>a+Math.random()*(b-a);
  function go(){{
    const v=view();
    if(reduce){{x=rnd(v.x0,v.x1); y=rnd(v.y0,v.y1); rot=rnd(-40,40); put(); return}}
    let h=Math.random()*Math.PI*2, turn=0, sp=1100, t=0, last=performance.now();
    const dur=rnd(3.5,6), land={{x:rnd(v.x0,v.x1), y:rnd(v.y0,v.y1)}};
    flying=true; fly.classList.add('busy'); fly.style.zIndex=60;
    cancelAnimationFrame(raf);
    const step=now=>{{
      const dt=Math.min(.05,(now-last)/1000); last=now; t+=dt; const v=view();
      if(t<dur){{
        turn+=rnd(-1,1)*40*dt; turn*=.92;                      // wandering turn rate
        if(Math.random()<dt*2.2){{h+=rnd(-2.6,2.6); sp=rnd(1400,2000)}}   // sudden dart
        sp+= (rnd(700,1300)-sp)*dt*2;
        const cx=(v.x0+v.x1)/2, cy=(v.y0+v.y1)/2;              // steer back when near the edge
        if(x<v.x0||x>v.x1||y<v.y0||y>v.y1){{const want=Math.atan2(cy-y,cx-x); let d=want-h; d=Math.atan2(Math.sin(d),Math.cos(d)); h+=d*dt*6}}
        h+=turn*dt;
      }}else{{                                                 // home in on the landing spot and slow down
        const dx=land.x-x, dy=land.y-y, dist=Math.hypot(dx,dy);
        let d=Math.atan2(dy,dx)-h; d=Math.atan2(Math.sin(d),Math.cos(d)); h+=d*Math.min(1,dt*10);
        sp=Math.max(120,Math.min(sp,dist*4));
        if(dist<6){{x=land.x; y=land.y; flying=false; fly.classList.remove('busy'); put(); return}}
      }}
      x+=Math.cos(h)*sp*dt; y+=Math.sin(h)*sp*dt;
      let target=h*180/Math.PI-FACE, d=target-rot; d=((d+540)%360)-180; rot+=d*Math.min(1,dt*18);
      put(rnd(-1.5,1.5),rnd(-1.5,1.5));
      raf=requestAnimationFrame(step);
    }};
    raf=requestAnimationFrame(step);
  }}
  fly.addEventListener('click',go);
}})();

document.querySelectorAll('.lift').forEach(el=>{{
  const g=[...document.querySelectorAll(`[data-g="${{el.dataset.g}}"]`)];
  el.addEventListener('mouseenter',()=>g.forEach(x=>x.classList.add('up')));
  el.addEventListener('mouseleave',()=>g.forEach(x=>x.classList.remove('up')));
  el.addEventListener('focus',()=>g.forEach(x=>x.classList.add('up')));
  el.addEventListener('blur',()=>g.forEach(x=>x.classList.remove('up')));
}});
}}
</script>
<script src="peel.js"></script>
<script src="game1/cal3d.js"></script>
<script src="vr/juan3d.js"></script>
</body>
</html>
'''
open('/home/claude/psd/web/index.html', 'w', encoding='utf-8').write(page)
print(len(page), 'bytes,', len(items), 'elements')
