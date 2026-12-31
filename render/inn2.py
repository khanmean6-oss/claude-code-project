# ---- interior: walls, stair, storage and rooms (metres, page coordinates)
def tile(n,a,b,g,w,h,rough=.12,off=0):
    m,N,l,o=mat(n);q=N('NewGeometry');s=N('SeparateXYZ');l(q.outputs['Position'],s.inputs[0]);ad=N('Math',operation='ADD');l(s.outputs[0],ad.inputs[0]);l(s.outputs[1],ad.inputs[1]);cb=N('CombineXYZ');l(ad.outputs[0],cb.inputs[0]);l(s.outputs[2],cb.inputs[1])
    br=N('TexBrick',offset=off);br.inputs['Color1'].default_value=(*a,1);br.inputs['Color2'].default_value=(*b,1);br.inputs['Mortar'].default_value=(*g,1);br.inputs['Scale'].default_value=1;br.inputs['Mortar Size'].default_value=.0025;br.inputs['Brick Width'].default_value=w;br.inputs['Row Height'].default_value=h;l(cb.outputs[0],br.inputs[0])
    p=N('BsdfPrincipled',i_Roughness=rough);l(br.outputs[0],p.inputs['Base Color']);bp=N('Bump',i_Strength=.3,i_Distance=.002,invert=True);l(br.outputs['Fac'],bp.inputs['Height']);l(bp.outputs[0],p.inputs['Normal']);l(p.outputs[0],o.inputs[0]);return m
IW=surf('iwall',(.72,.7,.665),(.76,.74,.71),.85,1.5,.03,220);CE=surf('ceil',(.8,.79,.77),(.82,.81,.79),.9,1,.0,50)
OAK=surf('oakx',(.115,.117,.122),(.215,.218,.225),.42,5,.08,30,(.7,9,9),rnd=.1);OAKY=surf('oaky',(.115,.117,.122),(.215,.218,.225),.42,5,.08,30,(9,.7,9),rnd=.1);OAKZ=surf('oakz',(.115,.117,.122),(.215,.218,.225),.45,5,.08,30,(9,9,.7),rnd=.12)
FLW=surf('flw',(.27,.272,.277),(.4,.403,.41),.42,5,.08,30,(9,.7,9),rnd=.08);FLT=surf('floort',(.5,.48,.45),(.6,.58,.55),.22,1.6,.0,60,rnd=.035);MAR=surf('marb',(.6,.59,.57),(.86,.85,.83),.15,2.2,0,50)
SOF=surf('sofa',(.36,.34,.31),(.43,.41,.38),.95,70,.35,320);CU1=surf('cu1',(.02,.09,.13),(.03,.13,.18),.95,70,.3,320);CU2=surf('cu2',(.13,.133,.14),(.18,.183,.19),.95,70,.3,320);RUG=surf('rug',(.42,.39,.35),(.6,.57,.52),1,14,1,240)
LIN=surf('linen',(.74,.72,.69),(.8,.78,.75),.95,40,.25,260);DUV=surf('duvet',(.6,.59,.57),(.68,.67,.65),.95,30,.25,240);THR=surf('throw',(.09,.16,.17),(.13,.22,.23),.95,60,.5,260);THR2=surf('throw2',(.13,.133,.14),(.2,.203,.21),.95,60,.5,260)
CARD=surf('card',(.24,.24,.245),(.32,.32,.325),.85,8,.1,120,rnd=.1);TAPE=surf('tape',(.4,.4,.4),(.46,.46,.46),.3,3,0,50);SACK=surf('sack',(.62,.6,.54),(.72,.7,.64),.8,50,.6,420)
CHR=surf('chr',(.6,.6,.6),(.64,.64,.64),.14,2,0,50,metal=1);STE=surf('steel',(.42,.42,.43),(.5,.5,.51),.32,30,.02,200,(1,1,40),metal=1);CER=surf('cer',(.84,.84,.83),(.87,.87,.86),.08,1,0,50);BLK=surf('blk',(.008,.008,.009),(.012,.012,.013),.12,1,0,50)
def pl(n,c,ro=.35):return surf(n,tuple(v*.92 for v in c),c,ro,3,0,50)
CRB=pl('crb',(.03,.13,.32));CRG=pl('crg',(.05,.24,.1));CRR=pl('crr',(.42,.05,.03));SAND=pl('sand',(.55,.45,.33),.8)
def wat(n,c):
    m,N,l,o=mat(n);t=N('BsdfTransparent');t.inputs[0].default_value=(*c,1);g=N('BsdfGlossy');g.inputs['Roughness'].default_value=.05;f=N('LayerWeight',i_Blend=.12);x=N('MixShader');l(f.outputs[0],x.inputs[0]);l(t.outputs[0],x.inputs[1]);l(g.outputs[0],x.inputs[2]);l(x.outputs[0],o.inputs[0]);return m
BOT=wat('bot',(.62,.8,.9))
def mirror():
    m,N,l,o=mat('mir');g=N('BsdfGlossy');g.inputs[0].default_value=(.9,.92,.91,1);g.inputs['Roughness'].default_value=.0;l(g.outputs[0],o.inputs[0]);return m
MIR=mirror();LAMP=emis('lamp',(1,.76,.48),5);SHD=trans('shade',(.85,.74,.58),.6)
def sq(x,y,w,d,z,h,m,e=.3,wr=0,rz=0,nu=48,nv=28,rx=0):
    sg=lambda v,p:math.copysign(abs(v)**p,v);V=[];
    for i in range(nv+1):
        b=-math.pi/2+math.pi*i/nv
        for j in range(nu):
            a=6.28318*j/nu;px=sg(math.cos(b),e)*sg(math.cos(a),e);py=sg(math.cos(b),e)*sg(math.sin(a),e);pz=sg(math.sin(b),e)
            k=wr*(math.sin(px*9+py*4)*.5+math.sin(py*13-px*5)*.35+math.sin(px*21+py*17)*.2)
            V.append((px*w/2,py*d/2,pz*h/2+k))
    F=[(i*nu+j,i*nu+(j+1)%nu,(i+1)*nu+(j+1)%nu,(i+1)*nu+j) for i in range(nv) for j in range(nu)]
    me=bpy.data.meshes.new('sq');me.from_pydata(V,[],F);me.polygons.foreach_set('use_smooth',[True]*len(F));o=ob('sq',me,m);o.location=(x+w/2-2.5,y+d/2,z+h/2);o.rotation_euler=(rx,0,rz);return o
def prism(P,y0,y1,m):
    n=len(P);V=[(x-2.5,y,z) for y in(y0,y1) for x,z in P];F=[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)]
    me=bpy.data.meshes.new('pr');me.from_pydata(V,[],F);me.validate();o=ob('pr',me,m)
    import bmesh
    bm=bmesh.new();bm.from_mesh(me);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(me);bm.free();return o
def area(x,y,z,sx,sy,e,c=(1,.86,.7),rot=(0,0,0)):
    a=bpy.data.lights.new('a','AREA');a.shape='RECTANGLE';a.size=sx;a.size_y=sy;a.energy=e;a.color=c;o=bpy.data.objects.new('a',a);sc.collection.objects.link(o);o.location=(x-2.5,y,z);o.rotation_euler=rot;o.visible_camera=False;o.visible_glossy=False;return o
def rod(p,q,r,m):
    a=Vector((p[0]-2.5,p[1],p[2]));b=Vector((q[0]-2.5,q[1],q[2]));o=cyl(0,0,0,r,(b-a).length,m,seg=14);o.location=(a+b)/2;o.rotation_euler=(b-a).to_track_quat('Z','Y').to_euler();return o
def plant(x,y,z,h,seed,n=16):
    global R;R=random.Random(seed);mb=MB()
    for i in range(n):
        a=i*2.4+R.uniform(-.3,.3);hh=h*R.uniform(.45,1);rr=h*.3*R.uniform(.4,1);pts=[(rr*t**1.7*math.cos(a),rr*t**1.7*math.sin(a),hh*t) for t in(0,.35,.7,1)]
        for p0,p1 in zip(pts,pts[1:]):mb.add(np.array([(p[0]+.006*math.cos(k*1.257),p[1]+.006*math.sin(k*1.257),p[2]) for p in(p0,p1) for k in range(5)]),[(k,(k+1)%5,5+(k+1)%5,5+k) for k in range(5)],np.zeros((10,2)),1)
        l=R.uniform(.24,.36)*min(1,h);V,F,U=blade(l,l*.55,12,8,.18,R.uniform(.5,1.1),'ov',.006,2,i);mb.add(xf(V,pts[-1],a,R.uniform(.0,.7),R.uniform(-.3,.3)),F,U,0)
    inst(mb.mesh('pl',[PK,BARK]),x,y,z,1,0)
def pot(x,y,z,r,h,m):cyl(x,y,z+h/2,r*.78,h,m,seg=40,r2=r);cyl(x,y,z+h-.01,r*.9,.02,SOIL,seg=40)
def door(x,y,w,z,h,side):   # closed leaf shown on a wall face; side +1 faces +y
    yy=y if side>0 else y-.02
    box(x,yy,w,.02,z,h,OAKZ,.004)
    for q in((x-.05,.05,0,h+.05),(x+w,.05,0,h+.05)):box(q[0],yy-(.005 if side<0 else 0),q[1],.025,z+q[2],q[3],DK,.003)
    box(x-.05,yy-(.005 if side<0 else 0),w+.1,.025,z+h,.05,DK,.003);box(x+w-.12,yy+side*.03,.09,.02,z+1,.02,CHR,.004)
def pend(x,y,top,z,r=.16,m=DK):rod((x,y,z+.12),(x,y,top),.004,DK);cyl(x,y,z+.06,r,.14,m,seg=48,r2=.03);cyl(x,y,z+.0,r*.6,.012,LAMP,seg=30);area(x,y,z-.02,.2,.2,14)
def down(x,y,z,e=16):cyl(x,y,z-.005,.045,.012,LAMP,seg=24);area(x,y,z-.03,.12,.12,e)
def art(x,y,w,z,h,seed,side=-1):
    c=[((.5,.5,.49),(.03,.12,.16)),((.66,.65,.63),(.13,.14,.155)),((.7,.68,.62),(.06,.12,.06))][seed%3];m=surf('art%d'%seed,*c,.7,2.2+seed*.4,0,50)
    box(x,y,w,.03,z,h,DK,.003);box(x+.02,y+(-.004 if side<0 else .02),w-.04,.014,z+.02,h-.04,m,0)
def artx(x,y,d,z,h,seed):
    c=[((.5,.5,.49),(.03,.12,.16)),((.66,.65,.63),(.13,.14,.155)),((.7,.68,.62),(.06,.12,.06))][seed%3];m=surf('artx%d'%seed,*c,.7,2.2+seed*.4,0,50)
    box(x,y,.03,d,z,h,DK,.003);box(x+.02,y+.02,.014,d-.04,z+.02,h-.04,m,0)
# --- shell finishes
for x0,y0,x1,y1,z in((.2,.2,4.8,9.6,.013),(.2,9.6,4.8,13.3,.013)):
    nx=int((x1-x0)/.6)+1
    for i in range(nx):
        for j in range(int((y1-y0)/.6)+1):
            w=min(.598,x1-x0-i*.6);d=min(.598,y1-y0-j*.6)
            if w>.02 and d>.02:box(x0+i*.6,y0+j*.6,w,d,.004,.012,FLT,.001)
for k in range(26):
    for j in range(8):
        y=.2+j*1.75-(k%2)*.8;a,b=max(y,.2),min(y+1.745,13.3)
        for lo,hi in((.2,6),(7.9,13.3)):
            c0,c1=max(a,lo),min(b,hi)
            if c1>c0+.02:box(.2+k*.178,c0,.1765,c1-c0,M,.012,FLW,.0008)
box(3.58,6,1.22,1.9,M,.012,FLW,0)
for x0,y0,w,d in((.2,.2,4.6,5.7),(.2,7.93,4.6,5.37),(3.58,5.9,1.22,2.03)):box(x0,y0,w,d,3.325,.024,CE,0);box(x0,y0,w,d,6.675,.024,CE,0)
box(.2,7.9,4.6,.1,3.35,3.35,IW,0);box(3.58,5.9,1.22,.1,3.35,3.35,IW,0);box(2.7,4.3,.1,1.6,M,3.2,IW,0);box(2.7,8,.1,1.6,M,3.2,IW,0)
for x in(.2,4.795):
    for y0,d in((.2,5.7),(6,7.3)):box(x,y0,.005,d,0,6.7,IW,0)
# skirting
if VIEW=='cut':
    area(2,4.2,3.2,3,1,45,(1,.96,.9));area(2.5,2.5,2.4,2,1,20,(1,.96,.9),(1.2,0,0))
for x,y,w,d,z in((.205,.2,.012,5.7,0),(4.783,.2,.012,13.1,0),(.205,8.3,.012,5,0),(.205,.2,.012,4,M),(4.783,.2,.012,13.1,M),(.205,9.7,.012,3.6,M),(.2,4.188,2.6,.012,M),(.2,9.7,2.6,.012,M),(.2,13.288,4.6,.012,M),(2.8,4.2,.012,1.7,M),(2.8,8,.012,1.7,M),(2.8,5.888,1.06,.012,M),(2.8,8,1.06,.012,M)):box(x,y,w,d,z+.012,.08,WHT,.003)
exec(open(S+'stair.py').read())
# --- living
if VIEW in('liv','cg','pl','pk','hid'):
    box(.9,.8,3,4.3,3.17,.07,CE,.01)
    for q in((.95,.85,2.9,.02),(.95,5.03,2.9,.02),(.95,.85,.02,4.2),(3.83,.85,.02,4.2)):box(*q,3.255,.02,LAMP,0)
    for x in(1.5,3.3):
        for y in(1.5,3,4.5):down(x,y,3.17,9)
    box(1.05,1.35,2.35,2.9,.016,.014,RUG,.006)
    sq(.24,1.55,.92,2.5,.12,.3,SOF,.12);sq(.22,1.55,.24,2.5,.3,.5,SOF,.18)
    for y in(1.55,3.86):sq(.24,y,.92,.2,.2,.42,SOF,.2)
    for y in(1.76,2.81):sq(.4,y,.77,1.04,.36,.19,SOF,.2,.002);sq(.36,y+.02,.24,1.0,.5,.42,SOF,.3,.003)
    for y,m,rz in((1.82,CU1,.2),(2.15,CU2,-.1),(3.35,CU1,.1)):o=sq(.52,y,.17,.45,.55,.42,m,.55,.003,rz);o.rotation_euler.y=-.25
    cyl(1.95,2.75,.36,.44,.035,OAK,seg=72);cyl(1.95,2.75,.18,.05,.34,DK);cyl(1.95,2.75,.04,.26,.02,DK,seg=48)
    cyl(2.35,3.25,.26,.27,.03,MAR,seg=60);cyl(2.35,3.25,.13,.03,.24,DK)
    box(1.8,2.6,.24,.17,.38,.03,CU2,.003);box(1.82,2.62,.2,.14,.41,.025,LIN,.003);cyl(2.08,2.98,.42,.045,.09,CER,r2=.06)
    sq(1.45,.82,.78,.78,.22,.22,CU1,.25);sq(1.44,.7,.8,.22,.36,.5,CU1,.3)
    for a,b in((1.53,.88),(2.15,.88),(1.53,1.5),(2.15,1.5)):cyl(a,b,.12,.014,.22,DK)
    pot(.52,4.95,.012,.2,.42,CER);plant(.52,4.95,.42,1.35,3,20)
    rod((.45,4.45,.02),(.45,4.45,1.5),.012,DK);cyl(.45,4.45,.02,.14,.025,DK,seg=40);cyl(.45,4.45,1.6,.2,.28,SHD,seg=48,r2=.14);area(.45,4.45,1.55,.15,.15,6)
    for i in range(42):box(.205,1.35+i*.07,.028,.045,.02,2.95,OAKZ,.003)
    area(2.4,1.0,2.9,3,1,30,(1,.95,.9))
    down(4.2,7,3.32,10);down(3.6,11,3.32,14)
# --- kitchen and dining (also seen from the living room)
if VIEW in('liv','kit','cg','pl','pk','hid'):
    SPL=tile('spl',(.72,.71,.68),(.78,.77,.74),(.5,.49,.47),.2,.1,.12,.5)
    box(4.785,10.4,.012,2.9,.88,.75,SPL,0)
    box(4.24,10.45,.56,2.83,.1,.76,OAKZ,.002);box(4.3,10.45,.5,2.83,.0,.1,DK,0)
    for i in range(5):box(4.215,10.455+i*.566,.022,.56,.12,.7,WHT,.003);box(4.2,10.5+i*.566,.012,.47,.79,.014,DK,.002)
    box(4.18,10.43,.62,2.87,.86,.035,MAR,.004)
    for y0,d in((11.55,1.73),(10.05,.68)):
        n=round(d/.58)
        box(4.46,y0,.34,d,1.62,.82,WHT,.003)
        for i in range(n):box(4.442,y0+i*d/n+.003,.02,d/n-.006,1.625,.81,OAKZ,.003)
    box(4.48,11.55,.3,1.7,1.612,.01,LAMP,0)
    box(4.32,10.76,.48,.76,1.6,.09,STE,.006);box(4.55,11.0,.24,.28,1.69,.85,STE,.004)
    box(4.24,10.8,.5,.68,.896,.012,BLK,.004)
    for y in(10.98,11.3):cyl(4.49,y,.915,.075,.012,DK,seg=36);cyl(4.49,y,.93,.045,.02,DK,seg=24)
    cyl(4.49,10.98,1.0,.11,.12,STE,seg=48);cyl(4.49,10.98,1.065,.113,.012,CHR,seg=48)
    box(4.3,12.1,.4,.62,.892,.006,CHR,.002);box(4.33,12.13,.34,.56,.893,.007,DK,.002);rod((4.72,12.4,.89),(4.72,12.4,1.18),.012,CHR);rod((4.72,12.4,1.18),(4.5,12.4,1.18),.01,CHR);rod((4.5,12.4,1.18),(4.5,12.4,1.12),.01,CHR)
    box(4.2,9.74,.6,.64,.03,1.78,STE,.01);box(4.19,9.745,.012,.63,1.18,.62,STE,.004);box(4.165,10.3,.02,.025,.75,.35,DK,.003);box(4.165,10.3,.02,.025,1.25,.35,DK,.003)
    box(4.55,11.7,.03,.3,.9,.4,OAKY,.01);[cyl(4.62,12.86+i*.1,.98,.04,.16-.02*i,[CER,SAND,CU2][i],seg=28) for i in range(3)];pot(4.5,13.1,.895,.06,.11,CER);plant(4.5,13.1,.99,.28,9,12)
    box(.72,11.08,1.86,.92,.72,.045,OAK,.008)
    for x in(.86,2.38):
        for y in(11.16,11.86):box(x,y,.06,.06,.012,.71,DK,.004)
    for x in(.82,1.44,2.06):
        for y,b,t in((10.58,10.56,-.1),(12.08,12.5,.1)):
            sq(x,y,.44,.44,.43,.07,SOF,.2);o=sq(x,b,.44,.05,.55,.36,SOF,.25);o.rotation_euler.x=-t
            for u in(.05,.39):
                for v in(.05,.39):cyl(x+u,y+v,.225,.012,.43,DK,seg=12)
                rod((x+u,(y+.02 if t<0 else y+.42),.44),(x+u,b+.025,.75),.01,DK)
    for x in(1.2,2.1):pend(x,11.54,3.32,1.62,.17,DK)
    cyl(1.65,11.54,.81,.15,.07,CER,seg=48,r2=.2)
    for i in range(7):a=i*.9;sq(1.61+.08*math.cos(a)*(i>0),11.5+.08*math.sin(a)*(i>0),.085,.085,.81+.03*(i==0),.08,[CU2,YELM,CRGM][i%3] if False else [CU2,CRG,CRR][i%3],1,nu=24,nv=14)
    for x in(1.04,1.66,2.28):
        for y in(11.3,11.78):cyl(x,y,.772,.12,.012,CER,seg=40)
    artx(.206,11.0,.7,1.35,.95,1);artx(.206,11.85,.55,1.35,.95,2)
    for x,y in((3.2,10.5),(3.2,12.4),(1.6,10.2),(1.6,12.9)):down(x,y,3.32,13)
    area(2.4,10.2,3.0,3,1,22,(1,.95,.9));down(4.2,9.1,3.32,12)
    box(2.72,13.29,.38,.01,.6,1.1,IW,0) if False else None
if VIEW in('sto','st2','cut'):
    down(4.2,6.5,3.32,14);area(2.2,4.4,3.2,3,2,28,(1,.96,.9));area(1.9,7,6.5,1.5,1,18,(1,.92,.82))
    for x in(1.3,2.9):down(x,4.6,3.32,10)
    down(4.2,8.8,3.32,14);down(2.8,9.4,3.32,14);area(3,10.2,2.9,2.5,1.5,24,(1,.96,.9))
# --- bedrooms
def bed(x,y,hb,thr,acc):
    z=M+.012;box(x,y-.06,2.1,1.92,z+.08,.16,OAK,.01);box(x+.1,y+.1,1.85,1.6,z,.08,DK,0)
    sq(x+.02,y,2.0,1.8,z+.22,.27,LIN,.12);sq(x+.55,y-.05,1.52,1.9,z+.22,.33,DUV,.16,.008,0,120,60);sq(x+1.35,y-.065,.55,1.93,z+.235,.335,thr,.14,.008,0,120,60)
    for yy in(y+.1,y+.95):
        o=sq(x+.09,yy,.2,.74,z+.5,.46,LIN,.55,.005);o.rotation_euler.y=.45*-1;o=sq(x+.27,yy+.05,.18,.6,z+.5,.38,DUV,.55,.005);o.rotation_euler.y=-.55
    o=sq(x+.45,y+.65,.15,.5,z+.52,.28,acc,.55,.004);o.rotation_euler.y=-.6
    for k in range(5):sq(.205,y-.15+k*.42,.09,.415,z+.2,1.05,hb,.14)
def night(x,y,lamp=1):
    z=M+.012;box(x,y,.42,.44,z+.22,.26,OAK,.006);box(x+.415,y+.01,.012,.42,z+.235,.23,WHT,.003);[box(x+a,y+b,.025,.025,z,.22,DK) for a in(.02,.37) for b in(.02,.39)]
    cyl(x+.2,y+.22,z+.55,.055,.14,CER,r2=.03);cyl(x+.2,y+.22,z+.72,.12,.18,SHD,seg=40,r2=.09);cyl(x+.2,y+.22,z+.7,.03,.07,LAMP);area(x+.2,y+.22,z+.64,.1,.1,3)
for BV in([VIEW] if VIEW in('bd1','bd2') else ['bd1','bd2'] if VIEW=='cf' else ['bd1'] if VIEW=='pa' else ['bd2'] if VIEW=='pb' else []):
    for a,b,yy,z in((.9,3.3,.35,2.77),(3.65,4.75,.35,2.77),(.7,2.7,13.16,2.47)):rod((a,yy,M+z),(b,yy,M+z),.012,DK)
    y=1.25 if BV=='bd1' else 10.75;hb=CU1 if BV=='bd1' else SOF
    bed(.3,y,hb,THR if BV=='bd1' else THR2,CU2 if BV=='bd1' else CU1)
    night(.22,y+2.12);night(.22,y-.66)
    box(4.42,y+.1,.37,1.5,M+.012,.45,OAK,.006);pot(4.6,y+1.3,M+.462,.07,.13,CER);plant(4.6,y+1.3,M+.58,.4,5,12);box(4.765,y+.12,.03,1.05,M+.85,.62,BLK,.006)
    box(1.35,y-.35,2.1,2.5,M+.013,.014,RUG,.006)
    a0=y-.2
    for i in range(34):box(.205,y-.15+i*.062,.022,.04,M+1.35,1.5,OAKZ,.003)
    y0,y1=(.2,4.2) if BV=='bd1' else (9.7,13.3)
    box(.7,y0+.55,3.3,y1-y0-1.1,6.5,.06,CE,.01)
    for q in((.75,y0+.6,3.2,.02),(.75,y1-.62,3.2,.02),(.75,y0+.6,.02,y1-y0-1.2),(3.93,y0+.6,.02,y1-y0-1.2)):box(*q,6.565,.02,LAMP,0)
    for x in(1.4,3.3):
        for yy in(y0+1,y1-1):down(x,yy,6.5,8)
    area(2.6,(y0+y1)/2,6.3,2.5,2,22,(1,.95,.9))
    if BV=='bd1':pot(.5,.6,M+.012,.16,.3,CON2);plant(.5,.6,M+.3,1.05,4,16)
    else:
        pot(3.35,12.9,M+.012,.17,.32,CON2);plant(3.35,12.9,M+.32,1.2,8,16);box(2.75,12.88,.0001,.0001,M,.0001,WHT,0)
# --- bathroom 2
if VIEW=='bth':
    TW=tile('tw',(.62,.6,.56),(.68,.66,.62),(.45,.43,.4),.6,.3,.16);TF=tile('tf',(.2,.2,.2),(.24,.24,.235),(.13,.13,.13),.3,.3,.4)
    for q in((.2,4.3,2.5,.012),(.2,5.888,2.5,.012),(.2,4.3,.012,1.6),(2.688,4.3,.012,1.6)):box(*q,M,3.2,TW,0)
    for i in range(9):
        for j in range(6):box(.2+i*.3,4.3+j*.3,.297,min(.297,1.6-j*.3),M+.004,.014,CON,.001)
    box(.21,4.31,2.48,1.58,6.0,.03,CE,0)
    box(1.14,4.95,.012,.94,M+.02,2.0,GL,0);box(1.13,4.95,.03,.94,M+.012,.02,DK,.002);box(1.13,4.94,.03,.02,M+.012,2.02,DK,.002);box(1.13,4.94,.03,.95,M+2.02,.02,DK,.002)
    rod((.23,5.2,M+1.0),(.23,5.2,M+2.15),.011,CHR);rod((.23,5.2,M+2.15),(.55,5.2,M+2.15),.011,CHR);cyl(.55,5.2,M+2.13,.12,.012,CHR,seg=48);box(.215,5.05,.05,.3,M+1.0,.05,CHR,.01);rod((.27,5.36,M+1.2),(.33,5.36,M+1.5),.02,CHR)
    box(.215,4.55,.1,.35,M+1.1,.02,MAR,.002);[cyl(.27,4.6+i*.1,M+1.2,.03,.16,[SAND,DK,CER][i],seg=24) for i in range(3)]
    sq(1.27,5.22,.37,.52,M+.02,.38,CER,.42);sq(1.265,5.2,.38,.48,M+.38,.045,CER,.5);sq(1.29,5.69,.36,.19,M+.03,.78,CER,.16);cyl(1.47,5.78,M+.815,.03,.012,CHR)
    box(1.78,5.42,.88,.46,M+.42,.36,OAK,.004);box(1.76,5.4,.92,.48,M+.78,.03,MAR,.004);sq(1.98,5.46,.46,.34,M+.81,.13,CER,.35);sq(2.01,5.485,.4,.29,M+.9,.055,CON,.4);rod((2.21,5.84,M+.81),(2.21,5.84,M+1.07),.012,CHR);rod((2.21,5.84,M+1.07),(2.21,5.7,M+1.05),.01,CHR)
    box(1.8,5.868,.84,.018,M+1.2,.95,MIR,.002);box(1.78,5.876,.88,.01,M+1.18,.99,LAMP,0)
    cyl(1.86,5.6,M+.87,.03,.12,SAND);pot(2.55,5.62,M+.81,.05,.09,CER);plant(2.55,5.62,M+.89,.24,6,10)
    rod((2.66,4.75,M+1.15),(2.66,5.25,M+1.15),.01,CHR);box(2.63,4.82,.04,.36,M+.62,.55,LIN,.012)
    for x,y in((.65,5.1),(1.6,4.8),(2.25,5.3)):down(x,y,6.0,9)
    area(1.5,4.9,5.95,1.5,.8,14,(1,.94,.87))
    if False:pass
else:
    door(1.9,4.2,.7,M,2.1,-1);door(3.9,5.9,.8,M,2.1,-1);door(3.9,6.0,.8,M,2.1,1);door(1.9,9.7,.7,M,2.1,1);door(3.9,8.0,.8,M,2.1,1);door(3.9,7.9,.8,M,2.1,-1)

def bathfix(z,yw,s,xt,xb):   # yw: wall behind the fixtures, s: -1 when they face the front
    Yb=lambda a,d:(yw-a-d) if s<0 else (yw+a)
    sq(xt,Yb(.16,.52),.37,.52,z+.02,.38,CER,.42);sq(xt,Yb(.18,.48),.38,.48,z+.38,.045,CER,.5);sq(xt+.02,Yb(.02,.19),.36,.19,z+.03,.78,CER,.16)
    box(xb,Yb(.01,.46),.8,.46,z+.42,.36,OAK,.004);box(xb-.02,Yb(.01,.48),.84,.48,z+.78,.03,MAR,.004);sq(xb+.17,Yb(.08,.34),.46,.34,z+.81,.13,CER,.35);sq(xb+.2,Yb(.1,.29),.4,.29,z+.9,.055,CON,.4);cyl(xb+.4,Yb(.03,.03),z+.93,.012,.24,CHR)
def wcfix():   # bathroom 1, 2.60 x 1.10, all of it behind and under the stair
    T=surf('tf3',(.16,.165,.17),(.24,.245,.25),.4,2,.05,60,rnd=.04)
    for i in range(5):
        for j in range(2):box(.9+i*.52,7+j*.55,.516,.546,.012,.014,T,.001)
    sq(1.09,7.36,.52,.37,.03,.38,CER,.42);sq(1.11,7.355,.48,.38,.39,.045,CER,.5);sq(.92,7.355,.19,.38,.03,.74,CER,.16);cyl(1.01,7.545,.77,.03,.012,CHR)
    box(2.5,7.79,.55,.31,.45,.33,OAK,.004);box(2.48,7.77,.59,.33,.78,.03,MAR,.004);sq(2.57,7.82,.4,.25,.81,.12,CER,.35);sq(2.6,7.845,.34,.2,.89,.045,CON,.4);rod((2.77,8.08,.81),(2.77,8.08,1.05),.012,CHR);rod((2.77,8.08,1.05),(2.77,7.96,1.03),.01,CHR)
    box(1.99,7.45,.13,.13,.026,.003,CHR,0)
if VIEW=='wc':
    TW=tile('tw',(.62,.62,.615),(.68,.68,.675),(.42,.42,.42),.6,.3,.16);wcfix()
    box(.9,7.0,2.6,.01,0,1.5,TW,0);box(.9,8.09,2.6,.012,0,3.3,TW,0);box(.9,7,.01,1.1,0,3.3,TW,0)
    slab([(.9,1.5),(3.5,1.5),(3.5,3.08),(1.2,1.59),(.9,1.58)],7.0,TW,.01)
    box(2.46,8.075,.63,.014,1.15,.8,MIR,.002);box(2.44,8.082,.67,.008,1.13,.84,LAMP,0)
    rod((2.0,8.06,1.0),(2.0,8.06,1.95),.011,CHR);box(1.9,8.04,.2,.05,.98,.05,CHR,.01);rod((2.0,8.04,1.85),(2.0,7.94,1.92),.012,CHR);cyl(2.0,7.92,1.89,.05,.02,CHR,seg=40)
    box(1.6,7.995,.26,.095,1.15,.02,MAR,.002);[cyl(1.66+i*.07,8.045,1.17,.025,.14,[SAND,DK,CER][i],seg=24) for i in range(3)]
    cyl(1.5,8.05,.68,.05,.1,CER,'x',seg=36)
    area(2.9,7.5,2.45,.8,.6,16,(1,.96,.9));area(1.9,8.0,2.9,1.2,.1,8,(1,.95,.88))
if VIEW in('cg','cf'):
    TF2=surf('tf2',(.2,.21,.21),(.27,.28,.28),.45,2,.05,60)
    if VIEW=='cg':
        wcfix()
        box(4.5,2.05,.28,1.7,.2,.3,OAKY,.006);box(4.74,2.1,.04,1.5,.75,.85,BLK,.006)
    else:
        for y0 in(4.3,8):box(.2,y0,2.5,1.6,M+.014,.012,TF2,0)
        bathfix(M+.012,5.9,-1,1.27,1.82);bathfix(M+.012,8.0,1,1.27,1.82)
        for y0 in(4.32,8.7):box(1.14,y0+(.0 if y0>8 else .62),.012,.88,M+.02,1.9,GL,0);box(1.13,y0+(.0 if y0>8 else .62),.03,.88,M+.012,.02,DK,.002)
        for y0 in(5.2,8.6):cyl(.55,y0,M+1.4,.1,.012,CHR,seg=40)
        for x in(2.688,2.8):box(x,8.3 if False else 4.32,.012,1.56,M,3.1,IW,0) if False else None
        stair(M,.1675,0)

if VIEW in('pl','pk'):
    box(4.48,1.9,.3,1.9,.2,.32,OAKY,.006)
    for i in range(3):box(4.468,1.905+i*.632,.014,.625,.215,.29,OAKZ,.003)
    box(4.75,2.1,.035,1.5,.85,.86,BLK,.008)
    for i in range(9):box(4.775,1.5+i*.31,.02,.3,.02,2.95,FAB,.004)
    box(4.55,2.0,.12,.12,.52,.2,CER,.01)
    for x,y in((4.2,6.5),(3.4,9.3)):down(x,y,3.32,12)
    rod((.25,.36,2.72),(1.25,.36,2.72),.012,DK);rod((3.85,.36,2.72),(4.78,.36,2.72),.012,DK)
