import numpy as np, cv2
SRC='/mnt/user-data/uploads/0eb4cbd2-image.png'; OUT='/home/claude/work/assets/'
im=cv2.imread(SRC); H,W=im.shape[:2]

def save(name,bgr,a,q=90):
    cv2.imwrite(OUT+name,np.dstack([bgr,a]),[cv2.IMWRITE_WEBP_QUALITY,q])

def poly(m,pts,v=255): cv2.fillPoly(m,[np.array(pts,np.int32)],v,cv2.LINE_AA)

def grab(box,sure,prob):
    mask=np.full((H,W),cv2.GC_BGD,np.uint8)
    x0,y0,x1,y1=box
    mask[y0:y1,x0:x1]=cv2.GC_PR_BGD
    p=np.zeros((H,W),np.uint8); poly(p,prob); mask[p>127]=cv2.GC_PR_FGD
    s=np.zeros((H,W),np.uint8); poly(s,sure); mask[s>127]=cv2.GC_FGD
    pad=14; sy=slice(max(0,y0-pad),min(H,y1+pad)); sx=slice(x0-pad,x1+pad)
    sub=mask[sy,sx].copy()
    cv2.grabCut(im[sy,sx],sub,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK)
    out=np.zeros((H,W),np.uint8); out[sy,sx]=np.where((sub==cv2.GC_FGD)|(sub==cv2.GC_PR_FGD),255,0)
    return out

# ---- foreground alpha (everything in front of the giant letters) ----
a=np.zeros((H,W),np.uint8)
# below the letters: the whole scene
a[356:700,:]=255
# bearded man (head and shoulders)
a|=grab((668,312,800,360),
        [(718,336),(750,332),(762,350),(762,359),(712,359),(710,346)],
        [(708,332),(722,320),(752,320),(772,336),(776,359),(698,359),(702,345)])
# standing woman
a|=grab((1040,292,1190,360),
        [(1102,316),(1130,316),(1140,340),(1146,359),(1092,359),(1094,336)],
        [(1090,310),(1108,300),(1134,302),(1150,322),(1160,359),(1078,359),(1084,334)])
# plant on the shelf
a|=grab((610,265,725,358),
        [(662,300),(678,300),(682,345),(660,345)],
        [(624,300),(645,278),(672,274),(700,292),(716,318),(700,340),(692,357),(642,357),(640,335),(622,322)])
# left monitor, AI Office screen
poly(a,[(522,309),(626,331),(626,360),(522,360)])
poly(a,[(756,311),(1017,311),(1017,360),(756,360)])
# ring lamp (outer minus hole)
ring=np.zeros((H,W),np.uint8)
cv2.ellipse(ring,((851.5,260.5),(262,70),0),255,-1,cv2.LINE_AA)
hole=np.zeros((H,W),np.uint8)
cv2.ellipse(hole,((852,265.5),(236,40),0),255,-1,cv2.LINE_AA)
ring=cv2.subtract(ring,hole); a=np.maximum(a,ring)

# remove the baked "watch video" caption at the left edge
bgr=im.copy()
txt=np.zeros((H,W),np.uint8)
g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)
txt[535:590,420:540]=((g[535:590,420:540]>95)*255).astype(np.uint8)
txt=cv2.dilate(txt,np.ones((5,5),np.uint8))
bgr=cv2.inpaint(bgr,txt,5,cv2.INPAINT_TELEA)

# soft edges of the whole layer
X0,Y0,X1,Y1=450,220,1300,680
al=a[Y0:Y1,X0:X1].astype(np.float32)/255
al=cv2.GaussianBlur(al,(0,0),0.7)
h,w=al.shape
yy,xx=np.mgrid[0:h,0:w].astype(np.float32); xx+=X0; yy+=Y0
def ramp(v,a0,a1): 
    t=np.clip((v-a0)/(a1-a0),0,1); return t*t*(3-2*t)
fade=ramp(xx,452,524)*(1-ramp(xx,1262,1299))*(1-ramp(yy,628,679))
# soften the hard line where the full rectangle starts (outside the letters)
side=1-(1-ramp(yy,356,392))*((xx<545)|(xx>1268))
al=al*fade*side
# keep the baked laptop lid out of the office layer
al=al*(1-ramp(xx,1240,1258)*(1-ramp(yy,505,540)))
save('office.webp',bgr[Y0:Y1,X0:X1],(al*255).astype(np.uint8))
print('office',X0,Y0,w,h)

# ---- laptop ----
m=np.zeros((H,W),np.uint8)
poly(m,[(1259,250),(1263,245),(1270,242),(1672,184),(1672,553),(1672,600),(1420,603),(1343,599),(1337,590),(1340,578),(1290,556),(1255,548),(1246,540),(1248,500)])
X0,Y0,X1,Y1=1244,180,1672,606
al=cv2.GaussianBlur(m[Y0:Y1,X0:X1].astype(np.float32)/255,(0,0),0.8)
save('laptop.webp',im[Y0:Y1,X0:X1],(al*255).astype(np.uint8),92)
print('laptop',X0,Y0,X1-X0,Y1-Y0)

# ---- ambient pieces ----
def feathered(name,x0,y0,x1,y1,l,t,r,b,q=82):
    c=im[y0:y1,x0:x1]; h,w=c.shape[:2]
    yy,xx=np.mgrid[0:h,0:w].astype(np.float32)
    al=np.ones((h,w),np.float32)
    if l: al*=ramp(xx,0,l)
    if r: al*=1-ramp(xx,w-1-r,w-1)
    if t: al*=ramp(yy,0,t)
    if b: al*=1-ramp(yy,h-1-b,h-1)
    save(name,c,(al*255).astype(np.uint8),q)
feathered('bokeh.webp',1278,84,1672,184,90,26,0,24)
feathered('plant-top.webp',0,110,66,300,0,30,24,30)
feathered('plant-low.webp',0,600,84,760,0,40,30,40)
feathered('table.webp',1244,590,1672,668,60,6,0,36)

# preview on magenta to check the cutout
f=cv2.imread(OUT+'office.webp',cv2.IMREAD_UNCHANGED)
al=f[:,:,3:]/255.0
prev=(f[:,:,:3]*al+np.array([200,0,200])*(1-al)).astype(np.uint8)
cv2.imwrite('/home/claude/work/prev_office.png',cv2.resize(prev,None,fx=2,fy=2))
f=cv2.imread(OUT+'laptop.webp',cv2.IMREAD_UNCHANGED); al=f[:,:,3:]/255.0
prev=(f[:,:,:3]*al+np.array([200,0,200])*(1-al)).astype(np.uint8)
cv2.imwrite('/home/claude/work/prev_laptop.png',cv2.resize(prev,None,fx=2,fy=2))
