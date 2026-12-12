"""Rebuild the self-contained KiCad sources from one connectivity table. Python 3.10+."""
from pathlib import Path
from uuid import uuid5, NAMESPACE_URL

BASE = Path(__file__).resolve().parents[1] / 'hardware'
BASE.mkdir(exist_ok=True)
lib = BASE / 'BE400.pretty'
lib.mkdir(exist_ok=True)
def uid(name):
    return str(uuid5(NAMESPACE_URL, 'be400/revA/'+name))

def num(x):
    return f'{x:.4f}'.rstrip('0').rstrip('.')

def pt(x,y):
    return num(x)+' '+num(y)

def write(path,data):
    path.write_text(data,encoding='utf-8',newline='\n')

term = 'KF301_2P'
parts = {'J1':(term,'12V IN','REG12','RTN')}
branches = [
    (16,'BE400','ROUTER','RUEF400',5.08,'4A'),
    (44,'ONT','FIBRE','30R135UU',5.08,'1.35A'),
    (72,'SWITCH','POE_DC','RUEF600',10.16,'6A')]
for i,(_,name,net,fuse,pitch,hold) in enumerate(branches,1):
    parts[f'F{i}']=(f'PTC_{round(pitch*100)}',fuse,'REG12',net)
    parts[f'J{i+1}']=(term,name,net,'RTN')
    parts[f'R{i}']=('R_AXIAL','3k3',net,f'L{i}')
    parts[f'D{i}']=('LED_3MM','GREEN','RTN',f'L{i}')

nets = dict.fromkeys(n for part in parts.values() for n in part[2:])
nets = {n:i for i,n in enumerate(nets,1)}
stroke='(stroke (width 0.2) (type default))'
def font(size=1,th=.16):
    return f'(effects (font (size {size} {size}) (thickness {th})))'

board=['(kicad_pcb (version 20240108) (generator "pcbnew") (general (thickness 1.6)) (paper "A4")',
    '(layers (0 "F.Cu" signal) (31 "B.Cu" signal) (36 "B.SilkS" user "b.silkscreen") (37 "F.SilkS" user "f.silkscreen") (38 "B.Mask" user) (39 "F.Mask" user) (44 "Edge.Cuts" user) (46 "B.CrtYd" user "b.courtyard") (47 "F.CrtYd" user "f.courtyard") (48 "B.Fab" user) (49 "F.Fab" user))',
    '(setup (pad_to_mask_clearance 0))','(net 0 "")']
for name,idx in nets.items():
    board.append(f'(net {idx} "/{name}")')

def silk(x,y,s,sz=1):
    board.append(f'(gr_text "{s}" (at {pt(x,y)}) (layer "F.SilkS") {font(sz)})')

def place(ref,x,y,rx,ry,top=False):
    kind,val,n1,n2=parts[ref]
    # Top block opens north. Both input and outputs have positive on left.
    if top:
        kind += '_N'
    if ref[0]=='J':
        dx,dy,w,h,dr,diam=5.08,0,10.3,8.4,1.5,3.5
    elif ref[0]=='F':
        dx,dy,w,h,dr,diam=0,int(kind[4:])/100,3.6,18 if kind=='PTC_1016' else 14.4,1.2,3.2
    elif ref[0]=='R':
        dx,dy,w,h,dr,diam=10.16,0,7,2.8,1,1.9
    else:
        dx,dy,w,h,dr,diam=2.54,0,4.4,4.4,1,1.9
    cx,cy=dx/2,dy/2
    def rect(a,b,c,d,layer='F.SilkS'):
        return f'(fp_rect (start {pt(a,b)}) (end {pt(c,d)}) {stroke} (fill none) (layer "{layer}"))'
    def render(local):
        fp=[f'(footprint "{kind if local else "BE400:"+kind}"']
        if local: fp.append('(version 20240108) (generator "pcbnew")')
        fp.append('(layer "F.Cu")')
        if not local: fp.append(f'(uuid {uid("pcb"+ref)}) (at {pt(x,y)})')
        fp.append(f'(property "Reference" "{"REF**" if local else ref}" (at {pt(rx,ry)}) (layer "F.SilkS") {font(.95)})')
        fp.append(f'(property "Value" "{kind if local else val}" (at 0 0) (layer "F.Fab") hide {font()})')
        if not local: fp.append(f'(path "/{uid(ref)}")')
        fp.append('(attr through_hole)')
        fp.append(rect(cx-w/2,cy-h/2,cx+w/2,cy+h/2,'F.Fab'))
        cw=max(w,dx+diam)+1
        fp.append(rect(cx-cw/2,cy-h/2-.5,cx+cw/2,cy+h/2+.5,'F.CrtYd'))
        if ref[0]=='F':
            for edge in [-2.1,2.1]:
                fp.append(f'(fp_line (start {pt(edge,cy-h/2)}) (end {pt(edge,cy+h/2)}) {stroke} (layer "F.SilkS"))')
        elif ref[0]=='D':
            fp.append(f'(fp_circle (center 1.27 0) (end 4.07 0) {stroke} (fill none) (layer "F.SilkS"))')
        else:
            fp.append(rect(cx-w/2,cy-h/2,cx+w/2,cy+h/2))
            if ref[0]=='J':
                yy=-3.3 if top else 3.3
                fp.append(f'(fp_line (start -2.5 {yy}) (end 7.6 {yy}) {stroke} (layer "F.SilkS"))')
        for pin,(px,py,n) in enumerate(((0,0,n1),(dx,dy,n2)),1):
            net='' if local else f'(net {nets[n]} "/{n}")'
            shape='rect' if pin==1 else 'circle'
            fp.append(f'(pad "{pin}" thru_hole {shape} (at {pt(px,py)}) (size {diam} {diam}) (drill {dr}) (layers "*.Cu" "*.Mask") {net})')
        return '\n'.join(fp)+')\n'
    board.append(render(False))
    file=lib/(kind+'.kicad_mod')
    if kind not in emitted:
        write(file,render(True))
        emitted.add(kind)

def track(n,w,*points):
    layer='B.Cu' if n=='RTN' else 'F.Cu'
    for p,q in zip(points,points[1:]):
        board.append(f'(segment (start {pt(*p)}) (end {pt(*q)}) (width {w}) (layer "{layer}") (net {nets[n]}))')

emitted=set()
board.append('(gr_rect (start 0 0) (end 96 56) (stroke (width 0.05) (type default)) (fill none) (layer "Edge.Cuts"))')
for i,(x,y) in enumerate([(4,4),(92,4),(4,52),(92,52)],1):
    board.append(f'(footprint "M3" (layer "F.Cu") (at {x} {y}) (property "Reference" "H{i}" (at 0 0) (layer "F.SilkS") hide {font()}) (attr exclude_from_pos_files exclude_from_bom board_only) (pad "" np_thru_hole circle (at 0 0) (size 3.4 3.4) (drill 3.4) (layers "*.Cu" "*.Mask")))')
place('J1',44,6,-5,0,True)
silk(44,12,'+');silk(49.08,12,'-')
silk(21,4,'BE400  /  DC HUB    A',1.25)
silk(21,8,'12V REGULATED ONLY')
silk(72,4,'6A TOTAL  /  PROTOTYPE')
silk(72,8,'NO BATTERY INPUT')
track('REG12',4,(44,6),(44,15))
track('RTN',4,(49.08,6),(49.08,15))
track('REG12',4,(16,15),(44,15),(72,15))
track('RTN',4,(21.08,15),(49.08,15),(77.08,15))
for i,(x,name,n,fuse,p,hold) in enumerate(branches,1):
    fy=26-p/2
    place(f'F{i}',x,fy,5,p/2-1.6)
    silk(x+8,28,hold+' HOLD',.9)
    place(f'J{i+1}',x,50,10.5,0)
    place(f'R{i}',x+8.5,34,5.08,-2.6)
    place(f'D{i}',x+13.62,40,5.9,0)
    silk(x+10.5,40,'K',.95)
    silk(x,44,'+');silk(x+5.08,44,'-')
    silk(x+2.54,40,name,1.05)
    track('REG12',3,(x,15),(x,fy))
    track(n,3,(x,fy+p),(x,34),(x,50))
    track(n,.5,(x,34),(x+8.5,34))
    track(f'L{i}',.5,(x+18.66,34),(x+18.66,36),(x+16.16,38.5),(x+16.16,40))
    track('RTN',3,(x+5.08,15),(x+5.08,40),(x+5.08,50))
    track('RTN',.5,(x+5.08,40),(x+13.62,40))
board.append(')')
write(BASE/'BE400.kicad_pcb','\n'.join(board))
write(BASE/'fp-lib-table','(fp_lib_table (version 7) (lib (name "BE400")(type "KiCad")(uri "${KIPRJMOD}/BE400.pretty")(options "")(descr "Rev A")))\n')

# Native schematic and local symbol library. All parts are passive, including
# the user-wired supply input. The PCB and schematic use the same stable UUIDs.
def fx(size=1.27):
    return f'(effects (font (size {size} {size})))'

def prop(name,value,x,y,hide=False):
    return f'(property "{name}" "{value}" (at {pt(x,y)} 0) {fx()} {"(hide yes)" if hide else ""})'

def sym(c,prefix):
    name={'J':'Block','F':'PPTC','R':'Resistor','D':'LED'}[c]
    def path(*points):
        return '(polyline (pts '+' '.join('(xy '+pt(*p)+')' for p in points)+') '+stroke+' (fill (type none)))'
    if c=='D':
        shape=path((-2,2),(2,0),(-2,-2),(-2,2))+path((2,2),(2,-2))+path((-3.81,0),(-2,0))+path((2,0),(3.81,0))
        for x in (0,2):
            shape+=path((x,1.7),(x+1.5,3.2),(x+.8,3.2),(x+1.5,3.2),(x+1.5,2.5))
    else:
        shape=f'(rectangle (start -3.81 1.52) (end 3.81 -1.52) {stroke} (fill (type none)))'
        if c=='F': shape+=path((-3.81,0),(3.81,0))+path((-2.54,-2.54),(-1.27,-2.54),(1.27,2.54))
        if c=='J': shape+=path((-3,0),(-1,0))+path((-2,1),(-2,-1))+path((1,0),(3,0))
    pins=''
    for pin in [1,2]:
        left=(pin==1) != (c=='D')
        pins+=f'(pin passive line (at {"-7.62 0 0" if left else "7.62 0 180"}) (length 3.81) (name "~" {fx(1)}) (number "{pin}" {fx(1)}))'
    return name,(f'(symbol "{prefix}{name}" (pin_names (offset 0) (hide yes)) (exclude_from_sim no) (in_bom yes) (on_board yes) '+
          prop('Reference',c,0,5.08)+prop('Value',name,0,-5.08)+prop('Footprint','',0,0,True)+prop('Datasheet','',0,0,True)+
          f'(symbol "{name}_0_1" {shape})(symbol "{name}_1_1" {pins}))')

write(BASE/'sym-lib-table','(sym_lib_table (version 7) (lib (name "BE400")(type "KiCad")(uri "${KIPRJMOD}/BE400.kicad_sym")(options "")(descr "Rev A")))\n')
write(BASE/'BE400.kicad_sym','(kicad_symbol_lib (version 20231120) (generator "kicad_symbol_editor")\n'+'\n'.join(sym(c,'')[1] for c in 'JFRD')+')\n')
root=uid('sheet')
sch=[f'(kicad_sch (version 20231120) (generator "eeschema") (uuid {root}) (paper "A4")',
    '(title_block (title "BE400   /   Regulated DC distribution") (rev "A") (comment 1 "Prototype     |     12 V DC only     |     6 A combined limit"))',
    '(lib_symbols '+'\n'.join(sym(c,'BE400:')[1] for c in 'JFRD')+')']
def note(x,y,t,s=1.5):
    sch.append(f'(text "{t}" (exclude_from_sim no) (at {pt(x,y)} 0) (effects (font (size {s} {s})) (justify left bottom)) (uuid {uid(t)}))')

def component(ref,x,y):
    kind,v,_,_=parts[ref]
    if ref=='J1': kind+='_N'
    name=sym(ref[0],'')[0]
    sch.append(f'(symbol (lib_id "BE400:{name}") (at {pt(x,y)} 0) (unit 1) (exclude_from_sim no) (in_bom yes) (on_board yes) (dnp no) (uuid {uid(ref)})')
    sch.append(prop("Reference",ref,x,y-5.08)+prop("Value",v,x,y+5.08)+prop("Footprint","BE400:"+kind,x,y,True)+prop("Datasheet","",x,y,True))
    for pin in [1,2]: sch.append(f'(pin "{pin}" (uuid {uid(ref+str(pin))}))')
    sch.append(f'(instances (project "BE400" (path "/{root}" (reference "{ref}") (unit 1)))))')

def wire(x,y,a,b):
    sch.append(f'(wire (pts (xy {pt(x,y)})(xy {pt(a,b)})) (stroke (width 0) (type default)) (uuid {uid(pt(x,y)+"-"+pt(a,b))}))')

def label(x,y,n):
    sch.append(f'(label "{n}" (at {pt(x,y)} 0) (effects (font (size 1.27 1.27)) (justify left bottom)) (uuid {uid(n+pt(x,y))}))')

note(22,24,'BE400     /     12 V distribution     /     Rev A',2.6)
note(22,32,'INPUT     From the buck-boost output only')
component('J1',55.88,41.91)
wire(27.94,41.91,48.26,41.91);label(27.94,41.91,'REG12')
wire(63.5,41.91,73.66,41.91);label(73.66,41.91,'RTN')
note(103,34,'All four terminal blocks use pin 1 for positive and pin 2 for return.')
note(103,41,'Charge path, pack fuse, low-voltage disconnect and regulator are external.')
note(103,48,'Do not connect the battery, charger or Ethernet pairs to this board.')
for i,(_,name,n,f,p,h) in enumerate(branches,1):
    y=64.77+35.56*(i-1)
    component(f'F{i}',55.88,y);component(f'J{i+1}',124.46,y)
    wire(27.94,y,48.26,y);label(27.94,y,'REG12')
    wire(63.5,y,76.2,y);wire(76.2,y,116.84,y);label(87.63,y,n)
    wire(132.08,y,148.59,y);label(148.59,y,'RTN')
    sch.append(f'(junction (at {pt(76.2,y)}) (diameter 0) (color 0 0 0 0) (uuid {uid(n+"dot")}))')
    z=y+15.24
    wire(76.2,y,76.2,z);wire(76.2,z,86.36,z)
    component(f'R{i}',93.98,z);component(f'D{i}',124.46,z)
    wire(101.6,z,116.84,z);label(107.95,z,f'L{i}')
    wire(132.08,z,148.59,z);label(148.59,z,'RTN')
    note(172,y,('BE400   /   12 V, 2.5 A adapter rating','Spare   /   12 V ONT only, up to 0.75 A','Switch DC input   /   one 8 W PoE load')[i-1],1.7)
    note(172,y+7,f'F{i}    {h} hold at room temperature')
note(22,168,'Green LEDs sense branch voltage only. A tripped PTC can still pass enough current to light an LED.')
note(22,176,'PTCs are secondary protection. Use the external DC fuses shown in the wiring guide.')
sch.append('(sheet_instances (path "/" (page "1"))))')
write(BASE/'BE400.kicad_sch','\n'.join(sch))
