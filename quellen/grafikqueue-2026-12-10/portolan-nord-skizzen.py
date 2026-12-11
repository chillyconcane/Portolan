from pathlib import Path
import subprocess,json,os,xml.etree.ElementTree as ET
r=Path('/tmp/portolan-grafik-nord');out=Path('/home/oe6pld/Dokumente/ChatGPT/Portolan/nacharbeit/grafikqueue-2026-12-10/norddalmatien');out.mkdir(parents=True,exist_ok=True)
tool='/home/oe6pld/Dokumente/ChatGPT/Portolan/pakete/grafikauftraege/kvarner/werkzeug/restyle_lageplan.py'
specs=[('2','img-04-02-novigrad-dalmatien-abschnittsuebersicht','Velebitski kanal und Novigradsko more',{'Karinsko more':[-38,-1],'Novigradsko more':[-15,-8]}),('3','img-04-03-silba-abschnittsuebersicht','Olib, Silba, Premuda und Molat',{'Prolaz Maknare':[12,0]}),('4','img-04-04-zadar-abschnittsuebersicht','Zadar und Zadarski kanal',{}),('6','img-04-06-telascica-abschnittsuebersicht','Dugi otok und Telašćica',{'Otočić Košara':[-22,-2]}),('9','img-04-09-sibenik-abschnittsuebersicht','Šibenik und Krka',{}),('a','img-04-10-primosten-abschnittsuebersicht','Primošten und Rogoznica',{'Smokvica Vela':[-8,10],'Rt Konj':[5,-4]})]
for n,id,title,move in specs:
 cfg={'title':title,'subtitle':'Küsten- und Ortsübersicht · Skizze, Norden oben, nicht zur Navigation','move':move};f=out/(id+'.json');f.write_text(json.dumps(cfg,ensure_ascii=False,indent=2));svg=out/(id+'.svg')
 a=subprocess.run(['python3',tool,str(r/f'quellen/hafenplaene-kapitel-4/k4-s{n}.svg'),str(svg),'--config',str(f),'--report'],env={**os.environ,'MPLCONFIGDIR':'/tmp/mpl-portolan'},capture_output=True,text=True,check=True)
 (out/(id+'-pruefung.json')).write_text(a.stdout);print(id,a.stdout.strip())
