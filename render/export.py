# Turn finished renders in render/out/ into the page's JPEG files: a light copy in img/ and a full-size copy in img/hd/.
# python export.py [name ...]   (no names: everything in out/)
import os,sys
from PIL import Image,ImageEnhance,ImageFilter
S=os.path.dirname(os.path.abspath(__file__));O=S+'/out/';D=S+'/../row-house/img/';os.makedirs(D+'hd',exist_ok=True)
NAME={'jas':'jasmine','hyd':'hydro','rveg':'roofveg','liv':'living','kit':'kitchen','bd1':'bed1','bd2':'bed2','bth':'bath','cut':'storecut','sto':'store'}
def clean(n,a):
    # Two small blemishes at 2560x1920: a dashed seam on the stair wall, and a leaf poking through the kerb
    if n=='cut' and a.width==2560:
        p=a.load()
        for x in range(850,1640):
            y=round(425-(x-855)*12/770)
            T=[p[x,y-10],p[x,y+10]]
            if min(sum(c) for c in T)<330 or abs(sum(T[0])-sum(T[1]))>60:continue
            for k in range(-9,10):p[x,y+k]=tuple(round(u+(v-u)*(k+10)/20) for u,v in zip(*T))
        # the handrail crosses the seam here: repeat the clean piece two balusters further down
        w=(64,46);m=Image.new('L',w,0);m.paste(255,(4,4,60,42));m=m.filter(ImageFilter.GaussianBlur(2))
        a.paste(a.crop((1142,433,1206,479)),(1196,396),m)
    if n=='jas' and a.width==2560:
        m=Image.new('L',(96,96),0);m.paste(255,(10,10,86,86));m=m.filter(ImageFilter.GaussianBlur(4))
        a.paste(a.crop((1714,1652,1810,1748)),(1804,1722),m)
OUTDOOR={'front','jasmine','hydro','roof','roofveg'}
for f in sorted(os.listdir(O)):
    n,e=os.path.splitext(f)
    if e!='.png' or (sys.argv[1:] and n not in sys.argv[1:]):continue
    turn=n[-2:].isdigit();m=NAME.get(n,n);a=Image.open(O+f).convert('RGB');clean(n,a)
    a=ImageEnhance.Color(a).enhance(1.15 if turn or m in OUTDOOR else 1.06)
    small=a.resize((800,800) if turn else (2560,1280) if n in('pl','pk','pa','pb') else (1400,round(1400*a.height/a.width)),Image.LANCZOS)
    a.filter(ImageFilter.UnsharpMask(1.2,45,2)).save(D+'hd/'+m+'.jpg',quality=86,optimize=True,progressive=True)
    small.filter(ImageFilter.UnsharpMask(.7,45,2)).save(D+m+'.jpg',quality=84,optimize=True,progressive=not turn)
    print(m,os.path.getsize(D+'hd/'+m+'.jpg')>>10,'KB')
