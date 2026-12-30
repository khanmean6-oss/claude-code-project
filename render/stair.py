# ---- glass stair with lit steps, open to the living room, and flush cupboards below it (used by inn.py and inn2.py)
TGL=wat('tgl',(.74,.75,.77));CAB=surf('cab',(.5,.49,.475),(.55,.54,.525),.45,1.2,.02,90);WPN=surf('wpn',(.46,.455,.45),(.53,.525,.515),.55,1.4,.03,120)
STP=surf('step',(.62,.59,.54),(.82,.79,.74),.16,2.4,0,50);BAS=surf('basket',(.42,.29,.16),(.55,.4,.24),.85,30,.5,120,rnd=.06);LINN=surf('linb',(.55,.52,.47),(.62,.59,.54),.95,60,.3,260)
SLED=emis('sled',(1,.74,.4),7)
r_=.175;g_=.27
CUTV=VIEW in('cut','sto')
def slab(P,y,m,t=.012):
    n=len(P);V=[(x-2.5,yy,z) for yy in(y,y+t) for x,z in P];F=[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)]
    me=bpy.data.meshes.new('sl');me.from_pydata(V,[],F);ob('sl',me,m)
def flight(z0,h,up):
    """nine risers from z0 along the front run (up=0) or back run (up=1)"""
    X=(lambda i:3.58-i*g_) if not up else (lambda i:1.15+i*g_)
    y=6 if not up else 7;zb=z0 if not up else z0
    P=[(X(0),zb+(.012 if not up else 0))]
    for i in range(1,10):P+=[(X(i-1),zb+i*h),(X(i),zb+i*h)]
    P+=[(X(9),zb+9*h-.17),(X(0),zb-.17)] if up else [(X(9),zb+9*h-.17),(X(0)-.264,zb+.012)]
    prism(P,y,y+.9,IW)
    for i in range(1,10):
        a=min(X(i-1),X(i));a=a if not up else a-.03
        box(a,y-.012,g_+.03,.924,zb+i*h,.032,STP,.006)
        xl=X(i-1)+(.012 if not up else -.018);box(xl,y+.03,.006,.84,zb+i*h-.014,.01,SLED,0)
    # glass, handrail and posts on the open side(s)
    zt=lambda x:zb+((3.58-x) if not up else (x-1.15))*h/g_
    return zt
def rail(zt,x0,x1,y,up,end=1):
    lo,hi=.06,.98
    slab([(x0,zt(x0)+lo+.12),(x1,zt(x1)+lo+.12),(x1,zt(x1)+hi),(x0,zt(x0)+hi)],y-.006,TGL)
    for q in(hi,):
        n=Vector((x1-x0,0,zt(x1)-zt(x0)));o=box((x0+x1)/2-n.length/2,y-.025,n.length,.05,(zt(x0)+zt(x1))/2+q,.05,DK,.006);o.rotation_euler.y=-math.atan2(n.z,n.x)
    for x in((x0,x1) if end else (x0,)):box(x-.02,y-.02,.04,.04,zt(x)+(.0 if x==x0 and not up else .05),hi+.02,DK,.003)
    k=3
    for i in range(k):
        x=x0+(x1-x0)*(i+.5)/k;cyl(x,y-.012,zt(x)+.26,.022,.03,CHR,'y')
def stair(z0,h,ground):
    z1=z0+10*h
    a=flight(z0,h,0);box(.2,6,.95,1.9,z1-.17,.17,IW,0);box(.2,5.988,.98,1.924,z1,.032,STP,.006);box(1.162,6.03,.006,.84,z1-.014,.01,SLED,0)
    b=flight(z1,h,1)
    rail(a,3.5,1.17,5.99 if ground else 6.0,0)                       # living-room side
    rail(lambda x:a(x),3.5,1.3,6.88,0,0)
    if ground:                                                          # landing guard, facing the living room
        slab([(.22,z1+.1),(1.13,z1+.1),(1.13,z1+1.0),(.22,z1+1.0)],5.985,TGL);box(.2,5.966,.97,.05,z1+.99,.05,DK,.006);box(.2,5.97,.04,.04,z1,1.0,DK,.003)
    rail(b,1.2,3.55,7.03,1)
    return a,b
ua=lambda x:max(.0,(3.58-x)/g_*r_-.17);ub=lambda x:1.58+(x-1.15)*r_/g_
stair(0,r_,1)
# lit wall panels in the stairwell
for i,(y,d) in enumerate(((6.0,.62),(6.64,.62),(7.28,.6))):box(.2,y,.018,d,1.8,4.8,WPN,.002)
for y in(6.625,7.265):box(.2,y,.012,.012,1.85,4.6,LAMP,0)
for i in range(5):box(.23+i*.67,7.885,.66,.016,1.8 if i<1 else 2.1+(i*.67)*.6,4.8 if i<1 else 4.5-(i*.67)*.6,WPN,.002)
box(1.0,7.872,.014,.012,1.85,4.6,LAMP,0)
# beam and slab edge over the open side
box(.2,5.9,3.4,.1,3.12,.24,CE,.002)
# cupboards under the first flight, flush with the stair, facing the living room
OPEN={'sto':(1,2,3)}.get(VIEW,())
DX=(.215,.68,1.15,1.72,2.29,2.86)
def basket(x,y,z,w,d,h,m=BAS):
    box(x,y,w,d,z,h,m,.012);box(x-.004,y-.004,w+.008,d+.008,z+h-.02,.022,m,.006);box(x+w/2-.05,y-.007,.1,.008,z+h*.6,.03,DK,.003);box(x+.012,y+.012,w-.024,d-.024,z+h-.004,.004,DK,0)
top=lambda x:min(1.55,ua(x)-.012)
box(.215,6.84,2.9,.012,.09,.35,CAB,0) if False else None
box(.2,6.03,2.95,.84,.012,.075,DK,0)                                  # plinth, set back
slab([(.2,.09),(3.14,.09),(1.15,1.4),(1.15,1.55),(.2,1.55)],6.865,CAB)
for k in range(5):
    x0,x1=DX[k],DX[k+1];P=[(x0+.003,.09),(x1-.003,.09),(x1-.003,top(x1)),(x0+.003,top(x0) if k>1 else 1.55)]
    if k==1:P[2]=(x1-.003,1.4)
    if k==1:P=[(x0+.003,.09),(x1-.003,.09),(x1-.003,1.55),(x0+.003,1.55)]
    if k not in OPEN:
        slab(P,5.985,CAB,.02);box((x1-.05) if k<3 else x0+.035,5.977,.012,.01,.55 if k<4 else .28,.22 if k<4 else .12,DK,.002)
    else:
        me=bpy.data.meshes.new('dr');n=4;y0=5.985;xh=x0 if k>1 else x0        # swung open on its hinge
        a=-1.85;V=[(xh-2.5+(x-x0)*math.cos(a)-t*math.sin(a),y0+(x-x0)*math.sin(a)+t*math.cos(a),z) for t in(0,.02) for x,z in P]
        me.from_pydata(V,[],[(0,1,2,3),(7,6,5,4)]+[(i,i+4,(i+1)%4+4,(i+1)%4) for i in range(4)]);ob('dr',me,CAB)
    if k:slab([(x0-.009,.09),(x0+.009,.09),(x0+.009,top(x0+.009)-.02 if k>1 else 1.53),(x0-.009,top(x0)-.02 if k>1 else 1.53)],6.02,CAB,.84)
    if k in(1,2,3):
        H=[.09]+[z for z in(.52,.95) if z+.3<top(x1 if k>1 else .7)]
        for j,z in enumerate(H):
            if j:box(x0+.01,6.05,x1-x0-.02,.8,z-.02,.02,CAB,0)
            lim=min(.32,(top(x1) if k>1 else 1.38)-z-.07);w=(x1-x0-.06)/2
            if lim>.12:
                for q in(0,1):basket(x0+.022+q*(w+.012),6.07,z,w,.5,lim if j%2==0 else lim*.8,BAS if (j)%2==0 else LINN)
        box(x0+.03,6.035,x1-x0-.06,.008,(top(x1) if k>1 else 1.4)-.03,.008,LAMP,0)
slab([(2.863,.09),(3.14,.09),(2.863,top(2.863))],5.985,CAB,.02)
slab([(1.2,.012),(3.5,.012),(3.5,3.08),(1.2,1.6)],7.405,WPN,.015)                    # clean back panel behind the first flight
# tall cupboards under the second flight, facing the kitchen: 0.45 m deep
KO=VIEW=='st2'
box(3.5,6.9,.08,1.0,0,1.6+(3.5-1.15)*r_/g_-.1,IW,0)
for q in((1.95,2.05),):box(q[0],7.9,q[1]-q[0],.1,0,3.35,IW,0)
box(2.05,7.9,1.53,.1,2.16,1.2,IW,0)
box(2.05,7.43,1.45,.012,.09,2.05,CAB,0);box(2.05,7.44,1.45,.5,.012,.08,DK,0)
for i in range(4):box(2.045+i*.483,7.43,.018,.53,.09,2.05,CAB,0)
for i in range(3):
    x=2.063+i*.483;w=.465
    for j,z in enumerate((.09,.52,.93,1.34,1.72)):
        box(x,7.45,w,.5,z-.018,.018,OAKY if j else CAB,.002);h=(.3,.27,.27,.24,.24)[j]
        if (i+j)%3!=2:basket(x+.02,7.56,z,w-.04,.36,h,BAS if j%2==0 else LINN);box(x+w/2-.05,7.922,.1,.008,z+h*.6,.03,DK,.002)
        else:
            for q in range(4):cyl(x+.07+q*.105,7.8,z+.095,.043,.19,CER,seg=24);cyl(x+.07+q*.105,7.8,z+.2,.045,.02,OAKZ,seg=24)
    box(x+.02,7.93,w-.04,.008,2.125,.008,LAMP,0)
    if KO and i<3:
        s=1 if i==0 else -1;xh=x-.005 if s>0 else x+w+.005
        if i==1:continue
        o=box(xh-.01,7.985,.02,.47,.09,2.06,CAB,.002)
    else:box(x-.006,7.985,w+.012,.02,.09,2.06,CAB,.002);box(x+(w-.04 if i%2==0 else .03),8.003,.012,.012,.95,.3,DK,.002)
