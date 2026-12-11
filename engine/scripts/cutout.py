import cv2,numpy as np,sys
from PIL import Image
def cut(src,dst,thr=235):
  im=cv2.imread(src); h,w=im.shape[:2]
  near=(im.min(2)>thr).astype(np.uint8)
  # flood from borders over near-white
  ff=np.zeros((h+2,w+2),np.uint8); bg=np.zeros((h,w),np.uint8)
  n,lab=cv2.connectedComponents(near)
  border=set(np.unique(np.r_[lab[0],lab[-1],lab[:,0],lab[:,-1]]))-{0}
  for b in border: bg[lab==b]=1
  # grabcut refine
  mask=np.where(bg==1,cv2.GC_BGD,cv2.GC_PR_FGD).astype(np.uint8)
  bgd=np.zeros((1,65),np.float64);fgd=np.zeros((1,65),np.float64)
  cv2.grabCut(im,mask,None,bgd,fgd,4,cv2.GC_INIT_WITH_MASK)
  fg=np.isin(mask,[cv2.GC_FGD,cv2.GC_PR_FGD]).astype(np.uint8)
  n,lab,st,_=cv2.connectedComponentsWithStats(fg)
  k=1+np.argmax(st[1:,4]); fg=(lab==k).astype(np.uint8)
  fg=cv2.morphologyEx(fg,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))
  # fill holes except true holes? keep holes (disc holes) -> only fill tiny
  a=cv2.GaussianBlur(fg.astype(np.float32),(3,3),0)
  rgba=np.dstack([cv2.cvtColor(im,cv2.COLOR_BGR2RGB),(a*255).astype(np.uint8)])
  ys,xs=np.where(fg>0); rgba=rgba[ys.min():ys.max()+1,xs.min():xs.max()+1]
  Image.fromarray(rgba).save(dst); print(dst,rgba.shape)
cut('/home/claude/paint/img/02_sanding_disc.jpg','/home/claude/reel/assets/disc.png',225)
cut('/home/claude/paint/img/03_putty_knife.jpg','/home/claude/reel/assets/knife.png',238)
