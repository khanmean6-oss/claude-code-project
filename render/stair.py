# ---- glass stair with lit steps, open to the living room, and flush cupboards below it (used by inn.py and inn2.py)
TGL=wat('tgl',(.74,.75,.77));CAB=surf('cab',(.5,.49,.475),(.55,.54,.525),.45,1.2,.02,90);WPN=surf('wpn',(.46,.455,.45),(.53,.525,.515),.55,1.4,.03,120)
STP=surf('step',(.62,.59,.54),(.82,.79,.74),.16,2.4,0,50);BAS=surf('basket',(.24,.24,.245),(.34,.34,.345),.85,30,.5,120,rnd=.06);LINN=surf('linb',(.55,.52,.47),(.62,.59,.54),.95,60,.3,260)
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
# bathroom 1 stands right behind the first flight and runs under the second one
slab([(.8,.012),(3.5,.012),(3.5,3.08),(1.2,1.59),(.8,1.58)],6.93,WPN,.05);box(.8,6.98,.1,1.12,0,1.58,IW,0)
slab([(.2,1.6),(1.2,1.6),(3.5,3.09),(3.5,3.35),(.2,3.35)],7.9,IW,.1)
box(3.5,6.93,.08,.98,0,1.6+(3.5-1.15)*r_/g_-.1,IW,0);box(3.5,7.9,.08,.3,0,3.35,IW,0);box(.2,8.1,3.38,.1,0,3.35,IW,0)
# its door is one of the grey panels that cover this corner: no frame, no handle, opened with a push catch
PNL=surf('panelg',(.115,.117,.122),(.215,.218,.225),.45,5,.08,30,(9,9,.7),rnd=.05)
box(3.579,6.93,.004,1.27,.012,3.2,DK,0);box(.205,8.199,3.375,.004,.012,3.3,DK,0)
for y,d in((6.93,.22),(7.15,.7),(7.85,.368)):
    box(3.583,y+.002,.018,d-.004,.016,2.09,PNL,.002);box(3.583,y+.002,.018,d-.004,2.11,.98,PNL,.002)
for i in range(6):
    box(.207+i*.5655,8.203,.5615,.018,.016,2.09,PNL,.002);box(.207+i*.5655,8.203,.5615,.018,2.11,1.2,PNL,.002)
