# Turn finished renders in render/out/ into the JPEG files used by the page.
# Expected names: <view>.png for single pictures, s00.png, cg00.png ... for turntable frames.
import os
from PIL import Image
S=os.path.dirname(os.path.abspath(__file__));O=S+'/out/';D=S+'/../row-house/img/'
NAME={'jas':'jasmine','hyd':'hydro','rveg':'roofveg','liv':'living','kit':'kitchen','bd1':'bed1','bd2':'bed2','bth':'bath','cut':'storecut','sto':'store'}
for f in sorted(os.listdir(O)):
    n,e=os.path.splitext(f)
    if e!='.png':continue
    turn=n[-2:].isdigit()
    Image.open(O+f).convert('RGB').save(D+NAME.get(n,n)+'.jpg',quality=82 if turn else 88,optimize=True)
    print(f,'->',NAME.get(n,n)+'.jpg')
