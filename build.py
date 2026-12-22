import json,sys
C=json.load(open('/home/claude/work/scrape/cardiff/cands.json'))
keep=list(map(int,open('/home/claude/work/scrape/cardiff/keep.txt').read().split()))
# friendlier names for the reveal
rename={'Millennium Stadium':'Principality Stadium','Cardiff International Arena':'Utilita Arena (Motorpoint)','Red Dragon Centre':'Red Dragon Centre','Penarth':'Penarth town centre','Voco St David\'s Cardiff Hotel':'voco St David\'s Hotel','Work of William Burges at Cardiff Castle':'Cardiff Castle (clock tower side)','Cardiff city centre':'Central Square','Senedd building':'The Senedd'}
P=[[rename.get(c['title'],c['title']),round(c['lat'],5),round(c['lon'],5),c['thumb'],c['artist'],c['lic'],c['page']] for c in (C[i] for i in keep)]
# corrected pins: where the photo was taken, by Commons file name
FIX={'The_Hayes_South_in_Cardiff.JPG':['The Hayes',51.4784,-3.1754],
     'The_Vulcan_Hotel_in_St_Fagans.jpg':['The Vulcan, St Fagans',51.48763,-3.27848],
     'Foreshore_at_Lavernock_Point_-_geograph.org.uk_-_836062.jpg':['Lavernock Point, looking to Penarth Head',51.40794,-3.1686],
     'Cruise_ship_Braemar_in_Queen_Alexandra_Dock,_Cardiff_(28281448544).jpg':['Cardiff Docks, seen from Penarth',51.44358,-3.1746]}
for p in P:p[:3]=FIX.pop(p[6].split('File:')[1],p[:3])
assert not FIX,FIX
s=open('template.html',encoding='utf-8').read().replace('__DATA__',json.dumps(P,separators=(',',':')))
s=''.join(ch if ord(ch)<128 else ('\\u%04X'%ord(ch) if ord(ch)<0x10000 else '\\u{%X}'%ord(ch)) for ch in s)
open('index.html','w').write(s);print(len(P),'photos')
