"""Cross-check exported files independently of the layout generator. Python 3.10+."""
import csv
from base64 import b64encode
from decimal import Decimal
import json
from pathlib import Path
import re
import xml.etree.ElementTree as ET
from zipfile import ZipFile, ZIP_DEFLATED

root = Path(__file__).resolve().parents[1]
out = root / 'output'
fab = out / 'fab'
xml = out / 'BE400.xml'
# Keep local machine paths out of the shared netlist.
xml.write_text(re.sub(r'<(source|uri)>[^<>]*/(BE400\.kicad_\w+)<', r'<\1>hardware/\2<', xml.read_text(encoding='utf-8')), encoding='utf-8')
actual = {n.get('name').strip('/'):set(x.get('ref')+'.'+x.get('pin') for x in n)
          for n in ET.parse(xml).findall('nets/net')}
expected = {'REG12':{'J1.1','F1.1','F2.1','F3.1'},
            'RTN':{'J1.2','J2.2','J3.2','J4.2','D1.1','D2.1','D3.1'}}
for i,name in enumerate(('ROUTER','FIBRE','POE_DC'),1):
    expected[name]={f'J{i+1}.1',f'F{i}.2',f'R{i}.1'}
    expected[f'L{i}']={f'D{i}.2',f'R{i}.2'}
assert actual == expected, actual
assert 'Errors 0  Warnings 0' in (out/'ERC.txt').read_text()
drc = (out/'DRC.txt').read_text()
for result in ['0 DRC violations','0 unconnected pads','0 Footprint errors']:
    assert result in drc
job=json.loads((fab/'BE400-job.gbrjob').read_text())
assert [x['Thickness'] for x in job['MaterialStackup'] if x['Type']=='Copper']==[.035,.035]
files = [fab/entry['Path'] for entry in job['FilesAttributes']]
assert len(files)==6 and all(f.is_file() and f.stat().st_size>200 for f in files)
for suffix,qty in [('PTH',26),('NPTH',4)]:
    path=fab/f'BE400-{suffix}.drl'
    coords=re.findall('^X(-?[0-9.]+)Y(-?[0-9.]+)',path.read_text(),re.M)
    assert len(set(coords))==qty and len(coords)==qty
    if qty==4:
        assert {(float(x),-float(y)) for x,y in coords}=={(4,4),(92,4),(4,52),(92,52)}
    files.append(path)
with ZipFile(out/'BE400-A-fab.zip','w',ZIP_DEFLATED) as z:
    for file in files+[fab/'BE400-job.gbrjob']:
        z.write(file,file.name)
with (root/'parts-UA.csv').open(encoding='utf-8-sig') as f:
    rows=list(csv.DictReader(f))
for row in rows:
    assert int(row['Buy_qty'])*Decimal(row['Unit_UAH'])==Decimal(row['Line_UAH'])
    assert row['Supplier_URL'].startswith('https://')
total=sum(Decimal(r['Line_UAH']) for r in rows)
report=['13 parts / 8 nets verified. Jack polarities, series paths and LED returns match.',
        '6 artwork layers, 26 plated and 4 non-plated holes. 35 um copper on both sides.',
        f'Parts budget UAH {total}. Four main modules UAH '+str(sum(Decimal(r['Line_UAH']) for r in rows[:4])),
        'The following are estimates, not hardware measurements. 85% energy accessible.']
for label,r,t,p in [('No ONT',12,0,8),('Planned',12,5,8),('Stress',17,6,12)]:
    load=(r+t+3+p/.85)/.9+1
    report.append(f'{label}: {load:.2f} W battery draw, 30 Ah = {384*.85/load:.2f} h, 20 Ah = {256*.85/load:.2f} h. 5 h needs {5*load/.85:.1f} Wh nominal.')
    assert 384*.85*.8/load > 5
    assert load + 14.4*6 < 172.8
report.append('30 Ah pack from 20 to 90 percent: 21 Ah / 6 A = 3.5 h minimum, excluding taper.')
print(*report,sep='\n')
(out/'checks.txt').write_text('\n'.join(report)+'\n',encoding='utf-8')
template = (root/'tools/planner.template.html').read_text(encoding='utf-8')
pic = b64encode((out/'front.svg').read_bytes()).decode()
(root/'planner.html').write_text(template.replace('PCB_VIEW','data:image/svg+xml;base64,'+pic),encoding='utf-8')
