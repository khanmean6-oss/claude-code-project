# ---- street front (shared by every scene): grey frame, covered terrace, balcony, wood panels, canopy and gate
FR=surf('frame',(.23,.235,.245),(.29,.295,.305),.6,1.2,.05,90)
GRA=surf('granite',(.045,.047,.052),(.085,.088,.095),.38,3,.05,120,rnd=.12)
GT1=surf('gtile',(.2,.205,.21),(.28,.285,.29),.5,2,.05,90,rnd=.07)
WP=surf('panel',(.68,.68,.68),(.74,.74,.74),.5,1.2,.03,120)
RWD=surf('rwood',(.06,.062,.067),(.125,.128,.135),.42,5,.12,30,(9,9,.7),rnd=.14)
SWD=surf('swood',(.12,.122,.127),(.23,.233,.24),.45,5,.12,30,(9,.7,9),rnd=.14)
MSH=surf('mesh',(.1,.102,.107),(.16,.162,.17),.4,2,0,50,metal=.6)
WLED=emis('wled',(1,.82,.56),13);WARM=emis('warm',(1,.62,.26),16)
EVE=VIEW=='front'
def spot(x,y,z,up,e,ang=70,c=(1,.6,.27)):
    if VIEW in('liv','kit','sto','st2','cut','bd1','bd2','bth','pk','pb'):return
    a=bpy.data.lights.new('sp','SPOT');a.energy=e*(3 if EVE else 2);a.color=c;a.spot_size=math.radians(ang);a.spot_blend=.5;a.shadow_soft_size=.02
    o=bpy.data.objects.new('sp',a);sc.collection.objects.link(o);o.location=(x-2.5,y,z);o.rotation_euler=(math.pi if up else 0,0,0)
def can(x,y,z,e=9):cyl(x,y,z-.055,.05,.11,DK);cyl(x,y,z-.112,.038,.006,WARM);spot(x,y,z-.13,0,e,115)
def wlamp(x,y,z,e=7):box(x-.045,y-.09,.09,.09,z,.3,DK,.004);box(x-.03,y-.075,.06,.06,z-.004,.006,WARM,0);box(x-.03,y-.075,.06,.06,z+.299,.006,WARM,0);spot(x,y-.06,z-.02,0,e);spot(x,y-.06,z+.32,1,e)
def star(x,y,z,e=2):
    box(x-.07,y-.06,.14,.06,z-.05,.1,DK,.004);cyl(x,y-.05,z,.025,.075,WARM,'x');spot(x,y-.05,z-.06,0,e,60);spot(x,y-.05,z+.06,1,e,60)
def soffit(x0,x1,y0,y1,z):
    n=int((x1-x0)/.105)
    box(x0,y0,x1-x0,y1-y0,z+.032,.02,DK,0)
    for i in range(n):box(x0+i*(x1-x0)/n+.004,y0,(x1-x0)/n-.012,y1-y0,z,.034,SWD,.003)
def spiky(seed,n=46,ln=.55,wd=.035,h=.35):
    global R;R=random.Random(seed);mb=MB()
    for i in range(n):
        t=i/n;V,F,U=blade(ln*R.uniform(.7,1.1),wd*R.uniform(.8,1.2),9,3,.3,R.uniform(.5,1.5),'ov');mb.add(xf(V,(0,0,h*(.35+.65*t)),i*2.4+R.uniform(-.2,.2),.15+1.15*t+R.uniform(-.15,.15),R.uniform(-.2,.2)),F,U,0)
    for a,b in((0,h),):
        mb.add(np.array([(.02*math.cos(k*1.257),.02*math.sin(k*1.257),z) for z in(a,b) for k in range(5)]),[(k,(k+1)%5,5+(k+1)%5,5+k) for k in range(5)],np.zeros((10,2)),1)
    return mb
TB=TZ+3.0                                              # top of the front beam
def fin(x):                                            # side wall of the frame, its top falling back towards the terrace
    P=[(-BA,-.3),(1.0,-.3),(1.0,TB-.45),(-BA+.3,TB+.32),(-BA,TB+.32)];n=5
    V=[(x+a-2.5,y,z) for a in(0,.2) for y,z in P];F=[tuple(range(n-1,-1,-1)),tuple(range(n,2*n))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]
    me=bpy.data.meshes.new('fin');me.from_pydata(V,[],F);ob('fin',me,FR)
if VIEW in('front','spin','ct','cf','cg','pl','pa','roof','jas','rveg','hyd','liv','bd1'):
    fin(-.003);fin(4.803)
else:
    for x in(0,4.8):box(x,-BA,.2,BA,-.3,8.8,FR,.004)
# terrace carried forward over the balcony, with its beam and wooden ceiling
box(.2,-BA+.02,4.6,BA-.02,6.62,.23,TILE,.002)
box(.2,-BA,4.6,.22,TB-.42,.42,FR,.004);box(.2,-BA+.2,4.6,2.0,TB-.3,.14,FR,.004)
soffit(.2,4.8,-BA+.22,.98,TB-.34)
box(.22,-BA+.3,4.56,.03,TB-.352,.012,WLED,0);box(4.72,-BA+.3,.03,1.95,TB-.352,.012,WLED,0)
for x in(.85,2.5,4.15):can(x,-.35,TB-.34)
box(.2,.98,4.6,.07,TB-.36,.2,DK)
# slanted louvres between the wooden ceiling and the frosted sunshade
for k in range(4):
    for i in range(8):
        x=.2+k*1.15;s=1 if k%2 else -1;o=box(x+.02,1.09+i*.085,1.11,.03,TB-.3,.05,DK,.002);o.rotation_euler.z=s*.42
box(.2,1.74,4.6,.06,TB-.33,.1,DK)
# white terrace parapet with thin black joints
for x,w in((.2,.42),(.645,.1),(.77,2.0),(2.795,.515)):box(x,-BA-.02,w,.12,6.85,1.1,WP,.003)
box(.2,-BA,3.13,.1,6.84,1.1,DK,0);box(3.33,-BA-.08,1.47,.18,6.6,1.27,WP,.003)
box(.2,-BA-.03,3.13,.15,7.95,.03,DK,.003);box(3.33,-BA-.09,1.47,.2,7.87,.03,DK,.003);box(.2,-BA-.03,3.13,.14,6.38,.45,WP,.004)
star(1.75,-BA-.02,7.42);star(4.05,-BA-.08,7.3)
box(.2,-BA+.1,4.6,.5,6.86,.62,SOIL,0);box(.2,-BA+.6,4.6,.05,6.85,.66,WP,.003)
def trim(o,front=True):                                           # cut away leaf tips that would pass through the side walls and the parapet
    import bmesh
    o.data=o.data.copy();mw=Matrix.LocRotScale(o.location,o.rotation_euler,o.scale);bm=bmesh.new();bm.from_mesh(o.data)
    bmesh.ops.delete(bm,geom=[v for v in bm.verts if abs((mw@v.co).x)>2.37 or front and (mw@v.co).y<-BA+.13 and (mw@v.co).z<8.0],context='VERTS');bm.to_mesh(o.data);bm.free()
SP=[spiky(310+i,54,.62,.04,.42).mesh('sp',[PK,BARK]) for i in range(2)]+[spiky(320,40,.42,.06,.14).mesh('sp2',[LT,BARK])]
SB=[bush(330+i,.34,.62,420,0,0,.075,.5).mesh('sb',[JL,PET,BUD,BARK]) for i in range(2)]
R=random.Random(31)
for x,m,s in((.55,SB[0],1.25),(.95,SP[0],1.05),(1.35,SP[2],.9),(1.7,SP[2],1),(2.05,SB[1],.75),(2.45,SP[1],.9),(2.75,SP[2],.9),(3.1,SB[1],.7),(3.55,SP[1],1),(3.95,SP[0],1.15),(4.4,SP[1],.95)):trim(inst(m,x,-BA+.42+R.uniform(-.04,.04),7.6,s*1.3))
# first floor: balcony with glass and black rail, grey column, tiled bay with a wooden planter
box(.2,-BA+.05,4.6,BA-.05,3.32,.18,TILE,.002)
box(.2,-BA-.02,3.13,.14,3.05,.5,WP,.004);box(3.33,-BA-.06,.24,.95,3.05,3.55,FR,.004)
box(.2,-BA+.01,3.13,.05,M+.06,.05,DK);box(.2,-BA+.01,3.13,.05,M+.3,.03,DK);box(.2,-BA,3.13,.07,M+1.03,.05,DK)
for x in(.2,1.22,2.25,3.28):box(x,-BA+.01,.05,.05,M,1.05,DK)
box(.2,-BA+.03,3.13,.008,M+.33,.7,GL,0)
for i in range(38):box(.24+i*.081,-BA+.025,.03,.02,M+.1,.21,DK,0)
soffit(.2,3.33,-BA+.1,-.0,6.48);box(.22,-BA+.2,3.09,.03,6.468,.012,WLED,0);box(.28,-BA+.2,.03,1.1,6.468,.012,WLED,0)
for x in(1.0,2.55):can(x,-.55,6.48)
box(3.57,-BA+.1,1.23,1.1,6.5,.1,WP,.002);can(4.18,-.6,6.5)
for i in range(4):
    for j in range(6):
        x=3.35+i*.365;w=.36 if i<3 else .35;z=M+j*.55;h=.545 if j<5 else .42
        if 3.85<x+w-.02 and x<4.43 and M+.88<z+h-.02 and z<M+2.68:
            for a,b in((x,3.85),(4.45,x+w)):
                if b-a>.03:box(a,-.03,min(b-a,w),.03,z,h,GT1,.002)
        else:box(x,-.03,w,.03,z,h,GT1,.002)
box(3.57,-BA,1.23,.04,3.05,1.35,DK,0)
for i in range(8):box(3.572+i*.153,-BA-.05,.149,.05,3.05,1.35,RWD,.003)
box(3.56,-BA-.055,1.24,.07,4.4,.035,DK,.003);box(3.57,-BA+.5,1.23,.05,3.5,.85,DK);box(3.57,-BA+.03,1.23,.47,3.5,.78,SOIL,0)
star(4.18,-BA-.05,3.75,1.5)
RB=bush(340,.42,.95,900,0,0,.08,.6).mesh('rb',[JL,PET,BUD,BARK]);trim(inst(RB,4.15,-BA+.28,4.3,1),False)
for x in(3.72,4.62):trim(inst(SP[2],x,-BA+.26,4.27,.8),False)
wlamp(.32,-.12,M+1.35,3) if False else None
for x,s in((.52,1.15),(2.95,1.0)):
    cyl(x,-.8,M+.2,.15,.4,GRA,seg=40,r2=.2);trim(inst(SP[0 if x<1 else 1],x,-.8,M+.36,s),False)
# ceiling over the front door
soffit(.2,4.8,-BA+.12,-.0,3.27)
box(.2,-BA+.0,4.6,.12,2.98,.36,WP,.003)
for x in(1,2.5,4):can(x,-.65,3.27)
# gate wall in dark stone, wood and black gate; the yard behind stays open to the sky for the plants
def gate():
    GH=2.45;X0,X1=.42,3.62
    for x,w in((0,X0),(X1,5-X1)):
        n=max(1,round(w/.7))
        for i in range(n):
            for j in range(4):box(x+i*w/n+.002,Y0,w/n-.004,.3,-.3+j*.72 if j else -.3,.716 if j<3 else GH+.3-2.16-.002,GRA,.002)
        box(x+.01,Y0+.01,w-.02,.28,-.3,GH+.3,DK,0)
    for i in range(5):box(i*1.0+.002,Y0,.996,.32,GH,.38,GRA,.002)
    box(-.02,Y0-.03,5.04,.38,GH+.38,.04,DK,.004)
    if VIEW=='jas':return
    y=Y0+.13
    for x in(X0,X1-.05):box(x,y,.05,.07,-.28,GH+.26,DK)
    for z in(-.28,GH-.07):box(X0,y,X1-X0,.07,z,.055,DK)
    x=X0+.05
    for k,w in(('w',.38),('m',.31),('w',.32),('s',.3),('b',.28),('s',.3),('w',.32),('m',.31),('w',.58)):
        if k=='w':
            n=round(w/.105)
            for i in range(n):box(x+i*w/n+.0015,y+.01,w/n-.003,.045,-.22,GH+.15,RWD,.003)
        elif k=='b':
            for i in range(2):box(x+i*w/2+.004,y+.005,w/2-.008,.055,-.22,GH+.15,DK,.004)
        elif k=='s':
            for i in range(7):box(x+.02+i*.041,y+.02,.017,.03,-.22,GH+.15,DK,.002)
        else:
            for i in range(6):box(x+.012+i*.056,y+.03,.007,.007,-.22,GH+.15,MSH,0)
            for i in range(43):box(x,y+.03,w,.007,-.2+i*.06,.007,MSH,0)
            for q in(x,x+w-.012):box(q,y+.015,.012,.04,-.22,GH+.15,DK,0)
        x+=w
    wlamp(.21,Y0,1.72,16);wlamp(4.18,Y0,1.72,16)
    box(3.62,Y0-.022,1.0,.024,1.28,.34,WP,.003);box(3.95,Y0-.035,.6,.02,1.32,.26,DK,.004)
    # movable planter beside the gate
    for q in((3.85,Y0-.42,.95,.04),(3.85,Y0-.08,.95,.04),(3.85,Y0-.38,.04,.3),(4.76,Y0-.38,.04,.3)):box(*q,-.36,.36,GRA,.004)
    box(3.88,Y0-.39,.9,.32,-.34,.3,SOIL,0)
    inst(SB[0],4.32,Y0-.24,-.02,1.0);inst(SP[2],4.05,Y0-.26,-.03,1.1);inst(SP[2],4.6,Y0-.26,-.03,1.1)
    for i in range(7):inst(SP[2],3.97+i*.12,Y0-.33,-.05,.6)

if EVE:
    for x,y,z,e in((2.5,1.6,6.6,110),(2.5,2.2,3.25,130),(2.5,1.4,TZ+2.2,25)):
        a=bpy.data.lights.new('rm','AREA');a.size=2;a.energy=e;a.color=(1,.72,.42);o=bpy.data.objects.new('rm',a);sc.collection.objects.link(o);o.location=(x-2.5,y,z)
