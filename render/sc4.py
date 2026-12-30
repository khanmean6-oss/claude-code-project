import bpy,sys,json,math,random,numpy as np
from mathutils import Vector,Matrix,Euler
import os;S=os.path.dirname(os.path.abspath(__file__))+'/'
VIEW,RX,RY,SPP,OUT=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),sys.argv[5]
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene;R=random.Random(7)
L,M,TZ,Y0,YE,BA=13.5,3.5,6.85,-5.2,14.8,1.2
# ---------- materials
def mat(n):
    m=bpy.data.materials.new(n);m.use_nodes=True;nt=m.node_tree;nt.nodes.clear();o=nt.nodes.new('ShaderNodeOutputMaterial')
    def N(t,**k):
        x=nt.nodes.new('ShaderNode'+t)
        for a,b in k.items():
            if a.startswith('i_'):x.inputs[a[2:].replace('_',' ')].default_value=b
            else:setattr(x,a,b)
        return x
    return m,N,nt.links.new,o
def ramp(N,a,b,p0=0,p1=1):
    r=N('ValToRGB');e=r.color_ramp.elements;e[0].color=(*a,1);e[1].color=(*b,1);e[0].position=p0;e[1].position=p1;return r
def surf(n,a,b,rough=.7,scale=2,bump=.15,bscale=60,stretch=(1,1,1),metal=0,rnd=0,spec=.5):
    m,N,l,o=mat(n);p=N('BsdfPrincipled');tc=N('TexCoord');mp=N('Mapping');mp.inputs['Scale'].default_value=stretch
    g=N('NewGeometry');l(g.outputs['Position'],mp.inputs[0])
    t=N('TexNoise',i_Scale=scale,i_Detail=9,i_Roughness=.62);l(mp.outputs[0],t.inputs['Vector']);r=ramp(N,a,b,.32,.7);l(t.outputs[0],r.inputs[0]);c=r.outputs[0]
    if rnd:
        oi=N('ObjectInfo');h=N('HueSaturation');mr=N('MapRange');mr.inputs['To Min'].default_value=1-rnd;mr.inputs['To Max'].default_value=1+rnd;l(oi.outputs['Random'],mr.inputs[0]);l(mr.outputs[0],h.inputs['Value']);l(c,h.inputs['Color']);c=h.outputs[0]
    l(c,p.inputs['Base Color']);p.inputs['Roughness'].default_value=rough;p.inputs['Metallic'].default_value=metal;p.inputs['Specular IOR Level'].default_value=spec
    t2=N('TexNoise',i_Scale=bscale,i_Detail=6);l(mp.outputs[0],t2.inputs['Vector']);b=N('Bump',i_Strength=bump,i_Distance=.01);l(t2.outputs[0],b.inputs['Height']);l(b.outputs[0],p.inputs['Normal']);l(p.outputs[0],o.inputs[0]);return m
WHT=surf('white',(.74,.73,.71),(.82,.81,.79),.75,1.2,.08,180)
CON=surf('concrete',(.27,.265,.255),(.43,.425,.41),.82,1.6,.25,45)
CON2=surf('concrete2',(.33,.325,.315),(.5,.49,.47),.85,2.5,.25,45)
TAUPE=surf('stone',(.33,.27,.21),(.5,.42,.34),.6,2.2,.1,40)
WDZ=surf('woodz',(.17,.07,.028),(.4,.2,.095),.48,5,.2,30,(9,9,.7),rnd=.22)
WDY=surf('woody',(.17,.07,.028),(.4,.2,.095),.48,5,.2,30,(9,.7,9),rnd=.22)
WDX=surf('woodx',(.25,.14,.07),(.5,.32,.18),.45,5,.15,30,(.7,9,9),rnd=.12)
DK=surf('dark',(.022,.023,.026),(.032,.033,.037),.38,5,.03,200,spec=.5)
ASP=surf('asphalt',(.05,.05,.052),(.11,.11,.112),.9,90,.7,260)
PAV=surf('pave',(.36,.345,.32),(.56,.54,.5),.8,3,.3,70,rnd=.13)
TILE=surf('tile',(.42,.41,.39),(.54,.53,.5),.42,2,.05,60,rnd=.05)
SOIL=surf('soil',(.025,.014,.008),(.07,.042,.024),.95,40,1,70)
PVC=surf('pvc',(.78,.79,.79),(.84,.84,.84),.3,3,.01,60)
BARK=surf('stem',(.1,.09,.04),(.2,.2,.09),.8,30,.5,90)
FAB=surf('fabric',(.3,.31,.33),(.38,.39,.41),.95,60,.4,300)
BED=surf('bed',(.7,.68,.64),(.78,.76,.72),.95,20,.2,200)
FLO=surf('floorw',(.3,.19,.11),(.46,.32,.2),.35,4,.05,40,(9,.7,9))
def emis(n,c,s):
    m,N,l,o=mat(n);e=N('Emission');e.inputs[0].default_value=(*c,1);e.inputs[1].default_value=s;l(e.outputs[0],o.inputs[0]);return m
LED=emis('led',(1,.72,.36),7);DOWN=emis('down',(1,.78,.5),14)
def glassm():
    m,N,l,o=mat('glass');t=N('BsdfTransparent');t.inputs[0].default_value=(.9,.94,.93,1);g=N('BsdfGlossy');g.inputs['Roughness'].default_value=.004;f=N('Fresnel',i_IOR=1.55);x=N('MixShader');ge=N('NewGeometry');mb=N('Math',operation='SUBTRACT');mb.inputs[0].default_value=1;l(ge.outputs['Backfacing'],mb.inputs[1]);mu=N('Math',operation='MULTIPLY');l(f.outputs[0],mu.inputs[0]);l(mb.outputs[0],mu.inputs[1]);l(mu.outputs[0],x.inputs[0]);l(t.outputs[0],x.inputs[1]);l(g.outputs[0],x.inputs[2]);l(x.outputs[0],o.inputs[0]);return m
GL=glassm()
def trans(n,c,tr=.5,rough=.8,op=1):
    m,N,l,o=mat(n);d=N('BsdfDiffuse');d.inputs[0].default_value=(*c,1);t=N('BsdfTranslucent');t.inputs[0].default_value=(*c,1);x=N('MixShader');x.inputs[0].default_value=tr;l(d.outputs[0],x.inputs[1]);l(t.outputs[0],x.inputs[2]);s=x
    if op<1:
        q=N('BsdfTransparent');y=N('MixShader');y.inputs[0].default_value=op;l(q.outputs[0],y.inputs[1]);l(x.outputs[0],y.inputs[2]);s=y
    l(s.outputs[0],o.inputs[0]);return m
CUR=trans('curtain',(.8,.77,.72),.45,op=.85);POLY=trans('poly',(.82,.86,.88),.75,op=.9)
def leafm(n,a,b,tr=.35,rough=.35,vein=0,coat=0):
    m,N,l,o=mat(n);p=N('BsdfPrincipled');g=N('NewGeometry');r=ramp(N,a,b);l(g.outputs['Random Per Island'],r.inputs[0]);c=r.outputs[0]
    if vein:
        uv=N('UVMap');sp=N('SeparateXYZ');l(uv.outputs[0],sp.inputs[0]);w=N('TexWave',wave_type='BANDS',bands_direction='DIAGONAL');mp=N('Mapping');mp.inputs['Scale'].default_value=(1,1,1);l(uv.outputs[0],mp.inputs[0])
        ab=N('Math',operation='SUBTRACT');ab.inputs[1].default_value=.5;l(sp.outputs[0],ab.inputs[0]);a2=N('Math',operation='ABSOLUTE');l(ab.outputs[0],a2.inputs[0])
        k=N('Math',operation='MULTIPLY_ADD');k.inputs[1].default_value=-1.1;l(a2.outputs[0],k.inputs[0]);l(sp.outputs[1],k.inputs[2])
        s=N('Math',operation='MULTIPLY');s.inputs[1].default_value=vein*6.283;l(k.outputs[0],s.inputs[0]);si=N('Math',operation='SINE');l(s.outputs[0],si.inputs[0])
        pw=N('MapRange');pw.inputs['From Min'].default_value=.8;pw.inputs['From Max'].default_value=1;pw.inputs['To Max'].default_value=.4;l(si.outputs[0],pw.inputs[0])
        mid=N('MapRange');mid.inputs['From Min'].default_value=.05;mid.inputs['From Max'].default_value=.0;mid.inputs['To Max'].default_value=.8;l(a2.outputs[0],mid.inputs[0])
        mx=N('Math',operation='MAXIMUM');l(pw.outputs[0],mx.inputs[0]);l(mid.outputs[0],mx.inputs[1])
        mc=N('MixRGB');mc.inputs[2].default_value=(min(1,b[0]*2+.12),min(1,b[1]*1.6+.1),b[2]*1.6+.05,1);l(mx.outputs[0],mc.inputs[0]);l(c,mc.inputs[1]);c=mc.outputs[0]
        bp=N('Bump',i_Strength=.35,i_Distance=.003,invert=True);l(mx.outputs[0],bp.inputs['Height']);l(bp.outputs[0],p.inputs['Normal'])
    l(c,p.inputs['Base Color']);p.inputs['Roughness'].default_value=rough
    t=N('BsdfTranslucent');h=N('HueSaturation');h.inputs['Value'].default_value=1.7;h.inputs['Saturation'].default_value=1.1;l(c,h.inputs['Color']);l(h.outputs[0],t.inputs[0]);x=N('MixShader');x.inputs[0].default_value=tr;l(p.outputs[0],x.inputs[1]);l(t.outputs[0],x.inputs[2]);l(x.outputs[0],o.inputs[0]);return m
JL=leafm('jasleaf',(.018,.07,.012),(.05,.15,.025),.25,.28,7)
VL=leafm('vine',(.03,.1,.015),(.09,.22,.035),.35,.4,0)
LT=leafm('lettuce',(.16,.36,.035),(.3,.52,.07),.45,.42,6);LR=leafm('lettucer',(.1,.02,.025),(.2,.16,.04),.4,.4,6);PK=leafm('pak',(.03,.13,.02),(.06,.2,.03),.3,.35,6)
PET=leafm('petal',(.86,.85,.8),(.93,.93,.9),.4,.6);PINK=leafm('pink',(.6,.03,.16),(.85,.12,.32),.4,.6);YEL=leafm('yel',(.85,.3,.01),(.95,.55,.03),.35,.6);BUD=leafm('bud',(.7,.76,.55),(.88,.88,.75),.3,.5)
GR=leafm('grass',(.05,.13,.015),(.13,.25,.04),.35,.5)
# ---------- geometry helpers
def ob(n,me,m=None):
    o=bpy.data.objects.new(n,me);sc.collection.objects.link(o)
    if m:me.materials.append(m)
    return o
def box(x,y,w,d,z,h,m,bev=.006):
    v=[(a,b,c) for a in(-w/2,w/2) for b in(-d/2,d/2) for c in(-h/2,h/2)];f=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]
    me=bpy.data.meshes.new('b');me.from_pydata(v,[],f);o=ob('b',me,m);o.location=(x+w/2-2.5,y+d/2,z+h/2)
    b=min(bev,min(w,d,h)*.3)
    if b>.0008:
        k=o.modifiers.new('b','BEVEL');k.width=b;k.segments=2
    return o
def cyl(x,y,z,r,h,m,axis='z',seg=28,r2=None):
    import bmesh
    bm=bmesh.new();bmesh.ops.create_cone(bm,cap_ends=True,segments=seg,radius1=r,radius2=r if r2 is None else r2,depth=h);me=bpy.data.meshes.new('c');bm.to_mesh(me);bm.free()
    for p in me.polygons:p.use_smooth=len(p.vertices)==4
    o=ob('c',me,m);o.location=(x-2.5,y,z)
    if axis=='x':o.rotation_euler=(0,math.pi/2,0)
    if axis=='y':o.rotation_euler=(math.pi/2,0,0)
    return o
class MB:
    def __init__(s):s.v=[];s.f=[];s.u=[];s.m=[];s.n=0
    def add(s,V,F,U,mi):
        s.v.append(V);s.f+= [tuple(i+s.n for i in q) for q in F];s.u.append(U);s.m+=[mi]*len(F);s.n+=len(V)
    def mesh(s,n,mats):
        V=np.concatenate(s.v);U=np.concatenate(s.u);me=bpy.data.meshes.new(n);me.from_pydata(V.tolist(),[],s.f)
        uv=me.uv_layers.new(name='UVMap');idx=np.array([l.vertex_index for l in me.loops]);uv.data.foreach_set('uv',U[idx].ravel())
        for m in mats:me.materials.append(m)
        me.polygons.foreach_set('material_index',s.m);me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));return me
def blade(ln,wd,nu=8,nv=5,fold=.25,curl=.6,shape='ov',ruf=0,rfq=5,ph=0):
    """leaf along +X, up +Z"""
    V=[];U=[]
    for i in range(nu+1):
        t=i/nu
        if shape=='ov':w=math.sin(math.pi*min(1,t**.75*.98+.01))**.8*(1-.15*t)
        elif shape=='let':w=(.28+.72*math.sin(math.pi*min(1,(t*.85+.12)))**.7)*(1 if t<.93 else .8)
        else:w=math.sin(math.pi*min(.99,.06+.8*t**.9))**.7
        a=curl*t;px=ln*(math.sin(a)/curl if abs(curl)>1e-4 else t);pz=ln*((1-math.cos(a))/curl if abs(curl)>1e-4 else 0)
        for j in range(nv+1):
            s=(j/nv-.5)*2;y=s*w*wd/2;z=pz*-1+abs(y)*fold
            if ruf:z+=ruf*abs(s)**1.6*(.2+t)*math.sin(rfq*6.283*t+ph+s*2.2)+ruf*.35*t**2*math.sin(s*7+ph)
            V.append((px,y,z));U.append((j/nv,t))
    F=[(i*(nv+1)+j,(i+1)*(nv+1)+j,(i+1)*(nv+1)+j+1,i*(nv+1)+j+1) for i in range(nu) for j in range(nv)]
    return np.array(V),F,np.array(U)
def xf(V,loc,yaw,pitch,roll=0,s=1):
    m=np.array(Euler((roll,-pitch,yaw),'XYZ').to_matrix());return V@m.T*s+np.array(loc)
def flower(mb,loc,yaw,pitch,r,mi,layers=2,pet=7,open_=.45,seed=0):
    base=np.array(Euler((0,math.pi/2-pitch,yaw),'XYZ').to_matrix())
    for k in range(layers):
        for i in range(pet):
            V,F,U=blade(r*(1-.28*k),r*.62*(1-.15*k),5,4,.25,.7,'pet');V=xf(V,(0,0,0),6.283*(i+.5*k)/pet+R.uniform(-.1,.1),open_*(.35+k*.75)+R.uniform(-.1,.1))
            mb.add(V@base.T+np.array(loc),F,U,mi)
def bush(seed,rad=.33,h=.55,nl=420,nf=38,nb=26,leaf=.07,lw=.6,fl='jas'):
    global R;R=random.Random(seed);mb=MB()
    for i in range(16):
        a=R.uniform(0,6.283);q=R.uniform(.3,1)*rad*.8;hh=h*R.uniform(.6,.95);pts=[(q*(t**1.4)*math.cos(a),q*(t**1.4)*math.sin(a),hh*t) for t in(0,.33,.66,1)]
        for p0,p1 in zip(pts,pts[1:]):
            V=[];
            for p in(p0,p1):
                for k in range(5):V.append((p[0]+.004*math.cos(k*1.257),p[1]+.004*math.sin(k*1.257),p[2]))
            mb.add(np.array(V),[(k,(k+1)%5,5+(k+1)%5,5+k) for k in range(5)],np.zeros((10,2)),3)
    def pt(o):
        a=R.uniform(0,6.283);c=R.uniform(-.35,1);s=math.sqrt(max(0,1-c*c));lump=1+.16*math.sin(3*a+seed)+.1*math.sin(5*a+c*4);return a,c,(rad*o*s*lump*math.cos(a),rad*o*s*lump*math.sin(a),h*.48+h*.52*o*c*lump)
    for i in range(nl):
        a,c,p=pt(R.uniform(.55,1)**.6);l=leaf*R.uniform(.65,1.2)
        for yy in((0,) if R.random()<.3 else(-.7,.7)):
            V,F,U=blade(l,l*lw,6,4,.3,R.uniform(.2,.9));mb.add(xf(V,p,a+yy+R.uniform(-.6,.6),math.asin(max(-1,min(1,c)))*.6+R.uniform(-.5,.4),R.uniform(-.4,.4)),F,U,0)
    for i in range(nf):
        a,c,p=pt(1.06);c=max(c,-.1);pi=max(.1,math.asin(min(1,c)))+R.uniform(-.3,.2)
        if fl=='jas':flower(mb,p,a,pi,R.uniform(.017,.024),1,2,7,.5)
        elif fl=='mar':flower(mb,p,a,pi,R.uniform(.03,.042),1,4,13,.55)
        else:flower(mb,p,a,pi,R.uniform(.035,.05),1,2,5,.4)
    for i in range(nb):
        a,c,p=pt(1.05);V,F,U=blade(.02,.011,5,4,1.6,.1);mb.add(xf(V,p,a,R.uniform(.3,1.2)),F,U,2);mb.add(xf(V,p,a,R.uniform(.3,1.2),3.14),F,U,2)
    return mb
def lettuce(seed,n=24,sz=.15,shape='let',ruf=.014):
    global R;R=random.Random(seed);mb=MB()
    for i in range(n):
        t=i/(n-1);l=sz*(1-.62*t)*R.uniform(.9,1.1);V,F,U=blade(l,l*(.92 if shape=='let' else .6),14,12,.12,(.75-1.2*t) if shape=='let' else .35,shape,ruf*(1-.3*t),R.uniform(3.5,5.5),R.uniform(0,6))
        mb.add(xf(V,(0,0,.01+.02*t),i*2.39996+R.uniform(-.12,.12),.28+1.02*t+R.uniform(-.06,.06),R.uniform(-.1,.1)),F,U,0)
    return mb
def vine(seed,ln):
    global R;R=random.Random(seed);mb=MB();x=y=0;n=int(ln/.028)
    for i in range(n):
        z=-i*.028;x+=R.uniform(-.006,.006);y+=R.uniform(-.004,.004)
        for k in(0,1):
            l=R.uniform(.026,.044)*(1 if i<n*.8 else .7);V,F,U=blade(l,l*.75,4,3,.3,.5);mb.add(xf(V,(x,y,z),R.uniform(-3.4,.3),R.uniform(-1.1,-.1),R.uniform(-.5,.5)),F,U,0)
    return mb
def grass(seed,n=60,h=.2,r=.06):
    global R;R=random.Random(seed);mb=MB()
    for i in range(n):
        l=h*R.uniform(.6,1.1);V,F,U=blade(l,.007,6,1,0,R.uniform(.3,1.3),'ov');mb.add(xf(V,(R.gauss(0,r/2),R.gauss(0,r/2),0),R.uniform(0,6.28),R.uniform(1,1.5)),F,U,0)
    return mb
def inst(me,x,y,z,s=1,rz=None,**k):
    o=ob('i',me);o.location=(x-2.5,y,z);o.scale=(s,s,s);o.rotation_euler=(k.get('rx',0),k.get('ry',0),R.uniform(0,6.28) if rz is None else rz);return o
def tree(name,leaf,bark,sc_,hue=.5,sat=1,val=1):
    d=json.load(open(S+f'as/{name}.json'));out=[]
    for k in('b','l'):
        P=np.array(d[k]['p']).reshape(-1,3);P=np.stack([P[:,0],-P[:,2],P[:,1]],1)*sc_;me=bpy.data.meshes.new(name+k);I=np.array(d[k]['i']).reshape(-1,3);me.from_pydata(P.tolist(),[],I.tolist());uv=me.uv_layers.new();idx=np.array([l.vertex_index for l in me.loops]);U=np.array(d[k]['u']).reshape(-1,2);uv.data.foreach_set('uv',U[idx].ravel());me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
        m,N,l,o=mat(name+k);tx=N('TexImage');A=S+'ez/package/src/lib/assets/'
        if k=='b':
            tx.image=bpy.data.images.load(A+f'bark/{bark}_color_1k.jpg');p=N('BsdfPrincipled',i_Roughness=.9);l(tx.outputs[0],p.inputs['Base Color']);nm=N('TexImage');nm.image=bpy.data.images.load(A+f'bark/{bark}_normal_1k.jpg');nm.image.colorspace_settings.name='Non-Color';q=N('NormalMap');l(nm.outputs[0],q.inputs['Color']);l(q.outputs[0],p.inputs['Normal']);l(p.outputs[0],o.inputs[0])
        else:
            tx.image=bpy.data.images.load(A+f'leaves/{leaf}_color.png');h=N('HueSaturation');h.inputs['Hue'].default_value=hue;h.inputs['Saturation'].default_value=sat;gi=N('NewGeometry');mr=N('MapRange');mr.inputs['To Min'].default_value=.65*val;mr.inputs['To Max'].default_value=1.25*val;l(gi.outputs['Random Per Island'],mr.inputs[0]);l(mr.outputs[0],h.inputs['Value']);l(tx.outputs[0],h.inputs['Color'])
            p=N('BsdfPrincipled',i_Roughness=.45);l(h.outputs[0],p.inputs['Base Color']);t=N('BsdfTranslucent');l(h.outputs[0],t.inputs[0]);x=N('MixShader');x.inputs[0].default_value=.4;l(p.outputs[0],x.inputs[1]);l(t.outputs[0],x.inputs[2]);q=N('BsdfTransparent');y=N('MixShader');gt=N('Math',operation='GREATER_THAN');gt.inputs[1].default_value=.5;l(tx.outputs[1],gt.inputs[0]);l(gt.outputs[0],y.inputs[0]);l(q.outputs[0],y.inputs[1]);l(x.outputs[0],y.inputs[2]);l(y.outputs[0],o.inputs[0])
        me.materials.append(m);out.append(me)
    return out
def ptree(T,x,y,z,s=1,rz=0):
    for me in T:inst(me,x,y,z,s,rz)
def curtain(x0,x1,y,z0,z1,m=CUR):
    n=int((x1-x0)*70);V=[];
    for i in range(n+1):
        x=x0+(x1-x0)*i/n;d=.035*math.sin(i*.62)+.012*math.sin(i*.23)
        V+=[(x-2.5,y+d,z0),(x-2.5,y+d*.8,z1)]
    me=bpy.data.meshes.new('cu');me.from_pydata(V,[],[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n)]);me.polygons.foreach_set('use_smooth',[True]*n);return ob('cu',me,m)
def wall(x,y,w,d,z,H,ops,m):
    c=x
    for a,b,s,h in ops:
        if a>c+.001:box(c,y,a-c,d,z,H,m,.002)
        if s:box(a,y,b-a,d,z,s,m,.002)
        if h<H:box(a,y,b-a,d,z+h,H-h,m,.002)
        c=b
    if x+w>c+.001:box(c,y,x+w-c,d,z,H,m,.002)
def frame(x0,x1,y,z0,z1,n,tr=None,cur=None,t=.055,d=.07):
    for i in range(n+1):box(x0+(x1-x0-t)*i/n,y,t,d,z0,(tr if tr and 0<i<n else z1)-z0,DK,.003)
    for z in[z0,z1-t]+([tr] if tr else[]):box(x0,y,x1-x0,d,z,t,DK,.003)
    box(x0+.01,y+d/2,x1-x0-.02,.006,z0+.01,z1-z0-.02,GL,0)
    if cur:
        for a,b in cur:curtain(a,b,y+(.32 if y<7 else -.24),z0-.02 if z0 in(0,M) else z0-.1,z1+.05)
# ---------- house shell
for x in(0,4.8):box(x,0,.2,L,-.3,7.95+.3,WHT,.004)
box(.2,0,4.6,L,-.3,.3,TILE,.002);box(.2,.2,4.6,L-.2,.0,.012,FLO,.0)
wall(.2,0,4.6,.2,0,3.35,[(.2,4.8,0,2.6)],TAUPE);wall(.2,0,4.6,.2,3.35,3.35,[(.5,1.7,.15,2.85),(2.5,4.5,1.05,2.85)],WHT)
wall(.2,13.3,4.6,.2,0,3.35,[(.8,2.6,.9,2.4),(3.15,3.95,0,2.1)],WHT);wall(.2,13.3,4.6,.2,3.35,3.35,[(.8,2.6,1.05,2.55)],WHT)
box(.2,.2,4.6,5.77,3.35,.15,WHT,0);box(.2,7.95,4.6,5.35,3.35,.15,WHT,0);box(3.58,5.97,1.22,1.98,3.35,.15,WHT,0)
box(.2,.2,4.6,5.75,6.7,.15,TILE,.002);box(.2,7.9,4.6,5.4,6.7,.15,TILE,.002);box(3.58,5.95,1.22,2,6.7,.15,TILE,.002)
box(.2,5.9,3.4,.1,3.35 if VIEW=='cut' else 0,3.35 if VIEW=='cut' else 6.7,WHT);box(.2,4.2,4.6,.1,3.5,3.2,WHT);box(.2,9.6,4.6,.1,3.5,3.2,WHT);box(.2,9.6,1.85,.1,0,3.35,WHT)
box(.2,0,4.6,.2,6.7,1.25,WHT);box(.2,13.3,4.6,.2,6.7,1.25,WHT);box(.2,-.01,4.6,.22,7.95,.041,CON2);box(.2,13.29,4.6,.22,7.95,.041,CON2)
for x in(-.005,4.795):box(x,0,.21,13.51,7.95,.04,CON2)
exec(open(S+'inn2.py').read())
# front openings
frame(.2,4.8,-.0,0,2.6,4,None,[(.25,1.15),(3.95,4.75)]);frame(.5,1.7,.03,M,M+2.7,2,M+2.2,[(.55,.95),(1.3,1.65)]);frame(2.5,4.5,.03,M+.9,M+2.7,4,M+2.2,[(2.5,3.15),(3.9,4.5)])
frame(.8,2.6,13.4,.9,2.4,2);frame(.8,2.6,13.4,M+.9,M+2.4,2,None,[(.8,1.35),(2.05,2.6)])
box(3.15,13.36,.8,.06,0,1.0,DK);box(3.25,13.352,.6,.075,.12,.78,OAKZ,.004);box(3.15,13.36,.1,.06,1.0,1.1,DK);box(3.85,13.36,.1,.06,1.0,1.1,DK);box(3.25,13.36,.6,.06,2.0,.1,DK);box(3.25,13.385,.6,.008,1.0,1.0,GL,0);box(3.86,13.32,.025,.05,.95,.16,CHR);box(3.84,13.44,.03,.05,.95,.16,PVC)
for x,w,z in((.68,2.04,2.5),(3.05,1.0,2.3),(.68,2.04,M+2.5)):box(x,13.45,w,.4,z,.07,DK)
# facade
for x in(0,4.8):box(x,-BA,.2,BA,-.3,8.8,CON,.004)
box(.2,-1.15,4.6,1.15,3.32,.18,TILE,.002);box(.2,-BA,1.8,.1,3.05,.5,WHT);box(2.15,-BA,2.65,.1,3.05,1.55,CON);box(2.15,-.8,2.65,.1,3.5,1.1,CON);box(2.15,-1.1,2.65,.3,3.5,1.03,SOIL)
for i in range(46):box(.2+i*.1,-1.14,.083,1.13,3.26,.04,WDY,.003)
box(.2,-1.12,4.6,1.1,3.3,.02,DK)
for x in(1,2.5,4):cyl(x,-.65,3.255,.055,.012,DOWN)
for i in range(18):box(.215+i*.103,-1.17,.016,.03,M-.0,1.06,DK,.002)
box(.2,-1.18,1.8,.05,M+1.05,.045,DK);box(.2,-1.17,1.8,.03,M+.06,.03,DK)
box(2,-BA-.03,.15,.6,3.05,5.2,WHT)
box(.2,-1.08,1.8,.05,6.35,1.7,DK)
for i in range(24):box(.205+i*.075,-BA-.01,.05,.12,6.35,1.72,WDZ,.004)
for x in(.608,.758):box(x-.0,-1.1,.018,.012,6.36,1.7,LED,0)
for i in range(18):box(.2+i*.1,-1.08,.083,1.08,6.33,.035,WDY,.003)
cyl(1.1,-.6,6.325,.055,.012,DOWN)
box(2.15,-1.0,2.65,.12,6.6,1.65,WHT);box(2.15,-1.5,2.65,1.5,6.55,.13,DK)
for i in range(27):box(2.16+i*.098,-1.47,.082,1.45,6.51,.035,WDY,.003)
for x in(2.8,4.1):cyl(x,-.85,6.505,.055,.012,DOWN)
box(4.775,-1.15,.02,.02,M+1.2,3.0,LED,0)
# stair room and roof terrace
for y,s in((5.9,0),(7.9,1)):
    wall(.2,y,4.6,.1,TZ,2.4,[(.9,2.4,.9,2.1),(3.8,4.6,0,2.1)],WHT);frame(.9,2.4,y,TZ+.9,TZ+2.1,2);frame(3.8,4.6,y,TZ,TZ+2.1,1)
for x in(0,4.8):box(x,5.9,.2,2.1,7.95,1.3,WHT)
box(0,5.3,5,3.3,TZ+2.4,.15,CON2,.01)
SH=(1.2,1.9,2.6,2.6)
for x in(1.2,3.72):
    for y in(1.9,4.42):box(x,y,.08,.08,TZ,2.3 if y<3 else 2.42,DK)
for y,z in((1.9,2.28),(4.42,2.4)):box(1.15,y,2.7,.06,TZ+z,.08,DK)
for i in range(5):
    o=box(1.2+i*.63,1.8,.05,2.8,TZ+2.39,.06,DK);o.rotation_euler.x=.047
o=box(1.12,1.78,2.76,2.84,TZ+2.44,.012,POLY,0);o.rotation_euler.x=.047
if VIEW in('roof','rveg','front','spin','ct'):
    for i in range(8):
        for j in range(24):
            y=.21+j*.6
            if y>13.2 or 5.3<y<7.9:continue
            box(.2+i*.6 if i<7 else 4.4,y,.592 if i<7 else .4,.592,TZ,.012,TILE,.002)
    box(2.05,2.75,.9,.9,TZ+.72,.04,WDX,.01);cyl(2.5,3.2,TZ+.36,.035,.72,DK);cyl(2.5,3.2,TZ+.02,.28,.03,DK)
    for x,y,b in((2.29,2.2,0),(2.29,3.78,1),(1.5,2.99,2),(3.08,2.99,3)):
        box(x,y,.44,.44,TZ+.42,.06,FAB,.02);bb={0:(x,y,.44,.04),1:(x,y+.4,.44,.04),2:(x,y,.04,.44),3:(x+.4,y,.04,.44)}[b];box(*bb,TZ+.46,.42,WDZ,.01)
        for u in(.02,.39):
            for v in(.02,.39):box(x+u,y+v,.03,.03,TZ,.43,DK)
    J=[bush(20+i,.3,.5,300,26,12).mesh('jr',[JL,PET,BUD,BARK]) for i in range(2)]
    P=[bush(30+i,.3,.52,300,34,0,.065,.6,'hib').mesh('pk',[JL,PINK,BUD,BARK]) for i in range(2)]
    Q=[bush(40+i,.26,.42,300,24,0,.055,.4,'mar').mesh('mg',[PK,YEL,BUD,BARK]) for i in range(2)]
    G1=[lettuce(50+i,22,.17).mesh('lr',[LT]) for i in range(2)]+[lettuce(56,22,.15).mesh('lrr',[LR])];G2=[lettuce(60+i,16,.24,'pak',.006).mesh('pr',[PK]) for i in range(2)]
    R=random.Random(3)
    for k,(x,y,w,d,fl) in enumerate([(.2,1,.6,4.5,1),(4.2,1,.6,3.6,1),(.2,9.4,.8,2.9,0),(2,9.2,.9,3.1,0),(4.1,9.2,.7,3.1,0)]):
        for q in((x,y,w,.05),(x,y+d-.05,w,.05),(x,y+.05,.05,d-.1),(x+w-.05,y+.05,.05,d-.1)):
            for z in range(4):box(*q,TZ+.01+z*.1,.097,WDX if q[2]>q[3] else WDY,.004)
        box(x+.04,y+.04,w-.08,d-.08,TZ+.05,.3,SOIL,0)
        n=int(d/(.4 if fl else .3))
        for i in range(n):
            for u in((.5,) if fl else ((.25,.75) if w<.85 else(.18,.5,.82))):
                me=R.choice(([J,P,Q][(i//2)%3]) if fl else(G1 if (k+int(u*3))%2 else G2));inst(me,x+w*u+R.uniform(-.03,.03),y+(i+.5)*d/n+R.uniform(-.03,.03),TZ+.34,R.uniform(.85,1.12)*(1.05 if fl else 1))
    for y0,d in((1,4.5),(9.4,2.9)):
        for i in range(7):box(.21,y0+i*(d-.03)/6,.03,.03,TZ+.4,1.45,WDZ)
        for z in(1.15,1.4,1.65,1.83):box(.22,y0,.02,d,TZ+z,.03,WDY)
        V=[vine(70+i,.6+.2*i).mesh('vt',[VL]) for i in range(4)]
        for i in range(int(d*22)):inst(R.choice(V),.27+R.uniform(0,.06),y0+R.uniform(.05,d-.05),TZ+1.86-R.uniform(0,.5),R.uniform(.9,1.3),R.uniform(1.2,2))
    cyl(.75,8.62,TZ+.6,.42,1.1,PVC,seg=48);cyl(.75,8.62,TZ+1.2,.43,.1,PVC,seg=48,r2=.18)
# ---------- hanging planter
V=[vine(1+i,.35+.11*i).mesh('v',[VL]) for i in range(7)];BT=[bush(80+i,.17,.3,150,0,0,.055,.55).mesh('bt',[VL,PET,BUD,BARK]) for i in range(3)]
R=random.Random(5)
for i in range(150):inst(R.choice(V),2.17+R.random()*2.6,-BA-.015-R.uniform(0,.05),4.63+R.uniform(-.03,.05),R.uniform(.85,1.25),R.uniform(-.4,.4))
for i in range(26):inst(R.choice(BT),2.22+i*.1,-1.0+R.uniform(-.1,.08),4.5,R.uniform(.8,1.2))
# ---------- front yard, gate, street
for i in range(9):
    for j in range(9):box(.1+i*.54,Y0+.32+j*.545,.532,.537,-.34,.045,PAV,.004)
box(0,Y0,5,-Y0,-.45,.1,CON);box(.2,-.3,3.95,.3,-.3,.15,TILE)
box(0,Y0,.1,4,-.3,2.1,CON);box(4.9,Y0,.1,4,-.3,2.1,CON)
for x,w in((0,.3),(3.5,.3),(4.7,.3)):box(x,Y0,w,.3,-.3,2.45,CON,.008)
box(0,Y0,5,.35,2.15,.38,CON,.008);box(0,Y0-.03,5,.41,2.53,.05,CON2,.008);box(3.8,Y0,.9,.3,-.3,.32,CON)
if VIEW!='jas':
    for i in range(40):box(.335+i*.079,Y0+.16,.016,.035,-.24,2.36,DK,.002)
    for i in range(4):box(.3+i*1.05,Y0+.155,.05,.045,-.26,2.4,DK)
    for z in(-.27,2.08):box(.3,Y0+.15,3.2,.055,z,.06,DK)
for i in range(7):box(3.8+i*.142,Y0+.14,.045,.12,.02,2.13,WHT,.004)
for i in range(16):box(3.8,Y0+.14,.9,.12,.02+i*.14,.04,WHT,.004)
box(.3,Y0+.1,3.2,.012,2.135,.012,LED,0);box(3.485,Y0+.1,.012,.012,.0,2.13,LED,0)
for x in(.105,3.615,4.815):box(x,Y0-.08,.08,.08,1.62,.2,DK);box(x+.015,Y0-.065,.05,.05,1.612,.006,DOWN,0)
# jasmine all along the bed beside the parking
JB=[bush(100+i,.31,.62,480,58,34).mesh('jas',[JL,PET,BUD,BARK]) for i in range(4)];R=random.Random(9)
HV=[lettuce(110+i,20,.18,'pak',.006).mesh('hv',[PK]) for i in range(2)]+[lettuce(114,22,.16).mesh('hl',[LT])]
for y,d in((-4.7,2.2),(-2.5,2.1)):
    for q in((4.2,y,.06,d),(4.26,y,.64,.06),(4.26,y+d-.06,.64,.06)):box(*q,-.3,.42,CON2)
    box(4.24,y+.04,.66,d-.08,-.3,.36,SOIL,0)
for i in range(14):
    y=-2.34+(i//2)*.3;inst(R.choice(JB),4.4+(i%2)*.17,y+R.uniform(-.05,.05),.03,R.uniform(.85,1.12))
for i in range(12):inst(R.choice(HV),4.4+(i%2)*.32,-4.5+(i//2)*.34,.06,R.uniform(.9,1.15))
GT=[grass(120+i).mesh('g',[GR]) for i in range(3)]
if VIEW in('front','jas','spin','cg','cf','ct','pl','pa'):
    for i in range(40):inst(R.choice(GT),3.83+R.random()*.84,Y0+R.uniform(.03,.12),.01,R.uniform(.7,1.2))
    AT=tree('ash2','ash','oak',.03,.5,1,.9);ptree(AT,4.25,Y0+.07,0,1.05,1)
if VIEW=='front':
    for x0 in(-14.05,5.05):
        for i in range(6):box(x0+i*2.34,Y0,2.32,.18,-.35,2.1,CON2,.01)
        box(x0,Y0-.02,14,.22,1.75,.06,CON,.01)
        box(x0,Y0+.2,14,22,-.5,.12,SOIL,0)
    n=0
    for i in range(46):
        for j in range(3):box(-16.9+i*.82 ,Y0-1.75+j*.5,.81,.49,-.42,.06,PAV,.005)
    box(-20,Y0-1.9,45,.15,-.52,.17,CON2,.02);box(-25,Y0-13,55,11.1,-.6,.08,ASP,0)
    for i in range(8):box(-15+i*4.5,Y0-5.6,2.2,.12,-.5195,.002,WHT,0)
    BU=tree('bush1','ash','oak',.035,.49,.95,.8);B2=tree('ash2','ash','oak',.018,.48,1,.75)
    for i in range(26):
        x=-.5-i*.5 if i<13 else 5.6+(i-13)*.5;ptree(BU if i%3 else B2,x,Y0-.1+R.uniform(-.05,.05),-.36,R.uniform(.6,.95),R.uniform(0,6))
    for i in range(150):
        x=R.choice((-.2-R.random()*8,5.2+R.random()*8));inst(R.choice(GT),x,Y0-.2-R.random()*.12,-.37,R.uniform(.8,1.5))
    O=tree('oak1','oak','oak',.115,.5,.95,.85);A=tree('ash1','ash','oak',.105,.49,.95,.85)
    for T,x,y,s,rz in((A,-2.6,-2.6,.86,0),(O,-5.6,1.5,1.05,2),(A,-9,-1,1,3),(O,-3.2,8,1.05,5),(O,7.7,-2.4,.86,1),(A,10.2,2,1.05,2.2),(O,13.4,-1,1,4),(A,8,9,1.05,.4),(O,-13,5,1.1,1),(A,15,7,1.1,2),(A,-7,12,1.2,4),(O,12,13,1.2,3)):ptree(T,x,y,-.4,s,rz)
    # neighbouring houses, plain
    box(-9.3,3,8.4,9,-.4,3.9,WHT);box(6,3,8,9,-.4,3.5,WHT)
if VIEW in('front','jas','spin','cg','cf','ct','pl','pa'):
    pre=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=S+'as/car.glb');new=[o for o in bpy.data.objects if o not in pre]
    e=bpy.data.objects.new('car',None);sc.collection.objects.link(e)
    for o in new:
        if o.parent is None:o.parent=e
    for m in bpy.data.materials:
        if m.name.startswith('Paint'):
            for nd in m.node_tree.nodes:
                if nd.type=='BSDF_PRINCIPLED':
                    q=nd.inputs['Base Color']
                    for lk in list(q.links):m.node_tree.links.remove(lk)
                    q.default_value=(.62,.63,.64,1) if '1' in m.name else (.03,.03,.034,1)
    e.location=(1.5-2.5,-2.55,-.17);e.rotation_euler=(0,0,0)
# ---------- hydroponics
if VIEW in('hyd','spin','kit','cg','cf','ct','pl','pk','pb'):
    box(0,L,5,1.3,-.45,.15,CON)
    for i in range(9):
        for j in range(3):box(.1+i*.54,L+.02+j*.42,.532,.412,-.32,.03,PAV,.004)
    box(0,L,.1,1.3,-.3,2.1,CON2);box(4.9,L,.1,1.3,-.3,2.1,CON2);box(0,YE-.1,5,.1,-.3,2.1,CON2)
    LE=[lettuce(200+i,26,.15,ruf=.017).mesh('a',[LT]) for i in range(4)];RE=[lettuce(210+i,26,.145,ruf=.017).mesh('r',[LR]) for i in range(2)];PA=[lettuce(220+i,15,.2,'pak',.005).mesh('p',[PK]) for i in range(2)];R=random.Random(4)
    for t in range(3):
        y=14.18+t*.17;z=.18+t*.46
        cyl(2.1,y,z,.052,3.6,PVC,'x');
        for x in(.3,3.9):cyl(x,y,z,.058,.05,PVC,'x')
        for i in range(12):
            x=.48+i*.295;cyl(x,y,z+.05,.028,.03,DK,seg=20);inst(R.choice([LE,RE,LE][t] if (i//4)%2==0 else [PA,LE,PA][t]),x,y,z+.058,R.uniform(1.05,1.28))
        if t<2:cyl(.3 if t else 3.9,y+.085,z+.23,.018,.5,PVC)
    for x in(.42,2.1,3.78):
        for t in range(3):box(x,14.18+t*.17-.02,.04,.04,-.3,.42+t*.46,PVC)
        box(x,14.16,.04,.42,-.28,.04,PVC)
    cyl(4.45,14.4,.0,.23,.6,PVC,seg=40);cyl(4.45,14.4,.315,.24,.03,DK,seg=40);cyl(4.18,14.35,.1,.018,.5,PVC,'x')
    for i in range(30):inst(R.choice(GT),.13+R.random()*4.7,14.68,-.3,R.uniform(.4,.7)) if False else None
# ---------- surroundings
def texm(n,f,sc_,val=1,sat=.85,hue=.5):
    m,N,l,o=mat(n);g=N('NewGeometry');mp=N('Mapping');mp.inputs['Scale'].default_value=(sc_,)*3;l(g.outputs['Position'],mp.inputs[0]);tx=N('TexImage');tx.image=bpy.data.images.load(S+f);l(mp.outputs[0],tx.inputs[0]);h=N('HueSaturation');h.inputs['Value'].default_value=val;h.inputs['Saturation'].default_value=sat;h.inputs['Hue'].default_value=hue;l(tx.outputs[0],h.inputs['Color']);p=N('BsdfPrincipled',i_Roughness=.95);l(h.outputs[0],p.inputs['Base Color']);b=N('Bump',i_Strength=.8,i_Distance=.04);l(tx.outputs[0],b.inputs['Height']);l(b.outputs[0],p.inputs['Normal']);l(p.outputs[0],o.inputs[0]);return m
LAWN=texm('lawn','ez/package/src/app/public/grass.jpg',.35,2.7,1.15,.52)
if VIEW!='front':
    O=tree('oak1','oak','oak',.115,.5,.95,.85);A=tree('ash1','ash','oak',.105,.49,.95,.85)
box(-4000,Y0+.2 if VIEW=='front' else -4000,8000,8000,-.62,.1,LAWN,0)
RT=surf('rooft',(.2,.06,.03),(.34,.12,.07),.8,3,.6,20);RG=surf('roofg',(.1,.11,.13),(.17,.18,.2),.7,3,.4,20)
def house(x,y,w,d,h,rm):
    box(x,y,w,d,-.5,h+.5,WHT,.02)
    a=x-2.5;V=[(a-.4,y-.4,h),(a+w+.4,y-.4,h),(a+w+.4,y+d+.4,h),(a-.4,y+d+.4,h),(a+w/2,y-.4,h+w*.33),(a+w/2,y+d+.4,h+w*.33)];me=bpy.data.meshes.new('rf');me.from_pydata(V,[],[(0,1,4),(2,3,5),(0,4,5,3),(1,2,5,4),(0,3,2,1)]);ob('rf',me,rm)
    for i in range(2):
        for z in(1,h-2.2):box(x+w*(.18+.42*i),y-.03,w*.2,.04,z,1.3,DK)
R=random.Random(12)
if VIEW not in('front','cg','cf'):
    for i in range(300):
        a=R.uniform(0,6.283);q=R.uniform(40,120);ptree(O if i%2 else A,2.5+q*math.cos(a),5+q*math.sin(a),-.5,R.uniform(.85,1.35),R.uniform(0,6))
    for i in range(26):
        a=i*.2417+R.uniform(-.05,.05);q=R.uniform(33,44);x=2.5+q*math.cos(a);y=5+q*math.sin(a)
        if y<-4:y-=6
        house(x-4,y-4,R.uniform(6,9),R.uniform(7,9),R.choice((3.4,3.6,6.6)),RT if i%3 else RG)
if VIEW in('spin','cg','cf','ct','pl','pa'):
    box(-40,Y0-1.75,85,1.55,-.42,.06,PAV,.005);box(-40,Y0-1.9,85,.15,-.52,.17,CON2,.02);box(-40,Y0-9,85,7.1,-.6,.09,ASP,0)
    for i in range(18):box(-38+i*4.5,Y0-5.4,2.2,.12,-.5095,.002,WHT,0)
if VIEW in('spin','cg','cf','ct','pl','pa'):
    BU=tree('bush1','ash','oak',.035,.49,.95,.8)
    for i in range(16):
        for x in((-.6-R.random()*.3),(5.6+R.random()*.3)):ptree(BU,x,.5+i*.85,-.52,R.uniform(.5,.8),R.uniform(0,6))
    for i in range(0):
        x=R.choice((-.3-R.random()*7,5.3+R.random()*7));inst(R.choice(GT),x,-5+R.random()*22,-.52,R.uniform(.5,1))
    for x,y,s in((-9,2,.6),(12,14,.6),(-8,17,.6),(14,3,.55)):ptree(O,x,y,-.5,s,x)
# ---------- light, camera, render
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;nt=w.node_tree;nt.nodes.clear();sk=nt.nodes.new('ShaderNodeTexSky');bg=nt.nodes.new('ShaderNodeBackground');ow=nt.nodes.new('ShaderNodeOutputWorld')
sk.sky_type='MULTIPLE_SCATTERING';sk.sun_disc=False;sk.sun_elevation=math.radians(38);sk.sun_rotation=math.radians(210);sk.altitude=50;bg.inputs[1].default_value=.13
nt.links.new(sk.outputs[0],bg.inputs[0]);nt.links.new(bg.outputs[0],ow.inputs[0])
SUN={'front':(-.55,-1,.95),'jas':(-1,-.55,1.25),'hyd':(-1.1,-.15,1.5),'roof':(-.7,-.9,1.2),'rveg':(-.8,.5,1.3),'spin':(-.75,-1,1.25),'cg':(-.8,-.75,1.75),'cf':(-.8,-.75,1.75),'ct':(-.75,-1,1.35),'pl':(.5,-1,.75),'pk':(-.35,1,1.1),'pa':(.55,-1,.7),'pb':(-.45,1,.7),'liv':(.5,-1,.75),'kit':(-.35,1,1.1),'sto':(.5,-1,.8),'st2':(.5,-1,.8),'cut':(.5,-1,.8),'bd1':(.55,-1,.7),'bd2':(-.45,1,.7),'bth':(0,-1,1)}[VIEW]
sl=bpy.data.lights.new('s','SUN');sl.energy=3.6;sl.angle=math.radians(.6);sl.color=(1,.93,.83);so=bpy.data.objects.new('s',sl);sc.collection.objects.link(so);so.rotation_euler=Vector(SUN).to_track_quat('Z','Y').to_euler()
CAM={'front':((-1.6,-20.5,1.7),(.05,-1.5,3.75),47),'jas':((.62,-3.95,1.28),(1.85,-1.45,.38),30),'hyd':((1.75,13.66,1.5),(-.35,14.62,.5),19),'roof':((-1.9,.45,TZ+1.65),(.6,4.6,TZ+.95),20),'rveg':((1.9,12.9,TZ+1.7),(-.5,8.6,TZ+.6),21),'spin':((0,-22,7),(0,4.8,3.6),38),'cg':((0,-22,7),(0,4.8,3.6),42),'cf':((0,-22,7),(0,4.8,3.6),40),'ct':((0,-22,7),(0,4.8,3.6),36),'pl':((.35,3.1,1.5),(.35,9,1.5),20),'pk':((.55,10.35,1.5),(.55,14,1.5),20),'pa':((.75,2.6,M+1.5),(.75,9,M+1.5),20),'pb':((.75,11.4,M+1.5),(.75,19,M+1.5),20),'liv':((1.95,.5,1.5),(-1.15,5.0,1.05),19),'kit':((.42,9.05,1.55),(.02,12.6,1.1),18),'sto':((2.2,6.62,1.5),(-.35,7.22,1.12),17),'cut':((-.35,2.05,1.5),(-.55,6.5,1.42),21),'st2':((.98,7.27,1.62),(-1.0,6.95,.78),15),'bd1':((1.35,4.08,M+1.55),(-1.35,1.0,M+.95),19),'bd2':((1.4,9.86,M+1.55),(-1.3,12.9,M+.95),19),'bth':((.08,4.42,M+1.5),(-1.35,5.75,M+1.0),16)}[VIEW]
cd=bpy.data.cameras.new('c');cd.lens=CAM[2];cd.clip_start=.03;cd.clip_end=20000;co=bpy.data.objects.new('c',cd);sc.collection.objects.link(co);co.location=CAM[0];co.rotation_euler=(Vector(CAM[1])-Vector(CAM[0])).to_track_quat('-Z','Y').to_euler();sc.camera=co
if VIEW=='front':
    co.rotation_euler=(math.pi/2,0,-math.atan2(CAM[1][0]-CAM[0][0],CAM[1][1]-CAM[0][1]));cd.shift_y=.2 if RY<=RX else .2
if VIEW in('jas','hyd'):cd.dof.use_dof=True;cd.dof.focus_distance=1.9;cd.dof.aperture_fstop=7
r=sc.render;r.engine='CYCLES';c=sc.cycles;c.samples=SPP;c.use_adaptive_sampling=True;c.adaptive_threshold=.02;c.use_denoising=True;c.max_bounces=9;c.diffuse_bounces=5;c.transparent_max_bounces=24;c.caustics_reflective=False;c.caustics_refractive=False;c.sample_clamp_indirect=6
r.resolution_x=RX;r.resolution_y=RY;r.image_settings.file_format='PNG';r.filepath=OUT;r.use_persistent_data=False
# Bright, clean daylight grade: exposure per view, cooler shadows warmed outdoors, sharper pixel filter
v_=sc.view_settings;v_.view_transform='AgX';IN=VIEW in('liv','kit','sto','st2','cut','bd1','bd2','bth','pl','pk','pa','pb');v_.look='AgX - Medium High Contrast'
v_.exposure={'hyd':1.2,'jas':1.1,'front':.95,'spin':.95,'cg':1.1,'cf':1.1,'ct':.95,'pl':1.0,'pk':1.0,'pa':1.0,'pb':1.0}.get(VIEW,1.2 if IN else .9)
v_.use_white_balance=True;v_.white_balance_temperature=6600 if IN else 7000;c.filter_width=1.15
import os
if VIEW[0]=='p':cd.type='PANO';cd.panorama_type='EQUIRECTANGULAR'
if os.environ.get('BD'):
    q=[float(v) for v in os.environ['BD'].split(',')];r.use_border=True;r.use_crop_to_border=False
    r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=q[0]/RX,q[1]/RX,1-q[3]/RY,1-q[2]/RY
if VIEW not in('spin','cg','cf','ct'):bpy.ops.render.render(write_still=True)
else:
    r.use_persistent_data=True;F=[int(v) for v in sys.argv[6].split(',')]
    CUT={'cg':1.55,'cf':M+1.7}.get(VIEW)
    if CUT:
        bpy.context.view_layer.update()
        for o in list(bpy.data.objects):
            if o.type=='LIGHT':
                if o.data.type=='AREA' and o.location.z>CUT:bpy.data.objects.remove(o)
            elif o.type=='MESH':
                bb=[o.matrix_world@Vector(v) for v in o.bound_box]
                if min(v.z for v in bb)>CUT-.004 and max(v.y for v in bb)>-1.6 and abs(sum(v.x for v in bb)/8)<2.9:bpy.data.objects.remove(o)
        SOLID={m.name for m in(WHT,CON,CON2,TAUPE,IW,TILE,OAK,OAKY,OAKZ,WDX,WDY,WDZ,DK,STE,CARD,CE)}
        for m in bpy.data.materials:
            if not m.node_tree:continue
            nt=m.node_tree;ou=next((n for n in nt.nodes if n.type=='OUTPUT_MATERIAL'),None)
            if not ou or not ou.inputs[0].links:continue
            src=ou.inputs[0].links[0].from_socket;N=nt.nodes.new;lk=nt.links.new
            g=N('ShaderNodeNewGeometry');sp=N('ShaderNodeSeparateXYZ');lk(g.outputs['Position'],sp.inputs[0])
            a=N('ShaderNodeMath');a.operation='GREATER_THAN';a.inputs[1].default_value=CUT;lk(sp.outputs[2],a.inputs[0])
            b=N('ShaderNodeMath');b.operation='GREATER_THAN';b.inputs[1].default_value=-1.6;lk(sp.outputs[1],b.inputs[0])
            c2=N('ShaderNodeMath');c2.operation='MULTIPLY';lk(a.outputs[0],c2.inputs[0]);ax=N('ShaderNodeMath');ax.operation='ABSOLUTE';lk(sp.outputs[0],ax.inputs[0]);lx=N('ShaderNodeMath');lx.operation='LESS_THAN';lx.inputs[1].default_value=2.7;lk(ax.outputs[0],lx.inputs[0]);bx=N('ShaderNodeMath');bx.operation='MULTIPLY';lk(b.outputs[0],bx.inputs[0]);lk(lx.outputs[0],bx.inputs[1]);lk(bx.outputs[0],c2.inputs[1])
            if m.name in SOLID:
                lp=N('ShaderNodeLightPath');e=N('ShaderNodeEmission');e.inputs[0].default_value=(.3,.3,.31,1) if m.name=='steel' else (.035,.05,.075,1) if m.name in('white','concrete','concrete2','stone','iwall','tile') else (.2,.12,.06,1);k=N('ShaderNodeMath');k.operation='MULTIPLY';lk(lp.outputs['Is Camera Ray'],k.inputs[0]);lk(g.outputs['Backfacing'],k.inputs[1]);mx=N('ShaderNodeMixShader');lk(k.outputs[0],mx.inputs[0]);lk(src,mx.inputs[1]);lk(e.outputs[0],mx.inputs[2]);src=mx.outputs[0]
            tr=N('ShaderNodeBsdfTransparent');mx=N('ShaderNodeMixShader');lk(c2.outputs[0],mx.inputs[0]);lk(src,mx.inputs[1]);lk(tr.outputs[0],mx.inputs[2]);lk(mx.outputs[0],ou.inputs[0])
    for k in F:
        a=math.radians(k*10)-math.pi/2
        T,q,h={'cg':(Vector((0,4.6,.2)),15.5,17.5),'cf':(Vector((0,5.4,M)),14.5,16.5),'ct':(Vector((0,6.6,TZ)),13,11),'spin':(Vector((0,4.8,3)),24,11)}[VIEW]
        if k==36:P=T+Vector((0,-.02,30));cd.type='ORTHO';cd.ortho_scale={'cg':21,'cf':18,'ct':16}[VIEW]
        else:P=T+Vector((q*math.cos(a),q*math.sin(a),h));cd.type='PERSP'
        co.location=P;co.rotation_euler=(T-P).to_track_quat('-Z','Y').to_euler()
        if k==36:co.rotation_euler=(0,0,math.pi/2) if False else (0,0,0)
        r.filepath=OUT%k;bpy.ops.render.render(write_still=True)
