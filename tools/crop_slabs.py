# usage: crop.py OUTDIR scan1.tif scan2.tif ...
import cv2,numpy as np,os,sys,json,zxingcpp
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
SLAB_W,SLAB_H=3.159,5.342  # inches
out=sys.argv[1];os.makedirs(out,exist_ok=True);res={}
for f in sys.argv[2:]:
    pil=Image.open(f).convert('RGB');im=np.array(pil);H,W=im.shape[:2]
    dpi=round(W/8.5); s=1000/W
    sm=cv2.resize(im,(1000,int(H*s)),interpolation=cv2.INTER_AREA)
    g=cv2.cvtColor(sm,cv2.COLOR_RGB2GRAY);h,w=g.shape;m=8
    e=cv2.Canny(cv2.GaussianBlur(g,(3,3),0),10,30);e=cv2.dilate(e,np.ones((3,3),np.uint8))
    e[:m,:]=0;e[-m:,:]=0;e[:,:m]=0;e[:,-m:]=0
    v=cv2.morphologyEx(e,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_RECT,(1,150)))
    hz=cv2.morphologyEx(e,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_RECT,(150,1)))
    boxes=[];topbot={}
    for qi,(qy,qx) in enumerate([(0,0),(0,1),(1,0),(1,1)]):
        y0,y1=qy*h//2,(qy+1)*h//2;x0,x1=qx*w//2,(qx+1)*w//2
        if qy==1 and qx in topbot: y0=max(y0,int(topbot[qx]+0.08*dpi*s))
        cv_=v[y0:y1,x0:x1].sum(0)/255/max(1,(y1-y0));ch=hz[y0:y1,x0:x1].sum(1)/255/(x1-x0)
        xs=np.where(cv_>0.25)[0];ys=np.where(ch>0.25)[0];ys=ys[ys>int(0.02*(y1-y0))]
        if len(xs)==0 or len(ys)==0: continue
        bx0,bx1,by0=(x0+xs.min())/s,(x0+xs.max())/s,(y0+ys.min())/s
        ew=SLAB_W*dpi
        if abs((bx1-bx0)-ew)>0.04*ew:
            cx=(qx*2+1)*W/4
            if abs(bx0+ew/2-cx)<abs(bx1-ew/2-cx): bx1=bx0+ew
            else: bx0=bx1-ew
        if qy==0: topbot[qx]=(by0+SLAB_H*dpi)*s
        p=0.06*dpi
        b=[int(max(0,bx0-p)),int(max(0,by0-p)),int(min(W,bx1+p)),int(min(H,by0+SLAB_H*dpi+p))]
        c=pil.crop(b);name=f"{os.path.basename(f)[:-4]}_{qi}"
        # barcode on label region
        lab=c.crop((0,0,c.width,int(c.height*0.3)))
        codes=[r.text for r in zxingcpp.read_barcodes(np.array(lab))]
        c2=c.copy();c2.thumbnail((1600,1600));c2.save(f"{out}/{name}.jpg",quality=85)
        res[name]={'box':b,'codes':codes}
    print(os.path.basename(f),[ (k,r['codes']) for k,r in res.items() if k.startswith(os.path.basename(f)[:-4])])
json.dump(res,open(f"{out}/index.json",'w'),indent=1)
