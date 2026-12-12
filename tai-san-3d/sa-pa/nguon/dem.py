import math,io,urllib.request,numpy as np,json
from PIL import Image
Z=12
W,E_,S,N=103.735,103.925,22.255,22.395
def tx(lon): return (lon+180)/360*2**Z
def ty(lat): return (1-math.asinh(math.tan(math.radians(lat)))/math.pi)/2*2**Z
x0,x1=int(tx(W)),int(tx(E_));y0,y1=int(ty(N)),int(ty(S))
big=np.zeros(((y1-y0+1)*256,(x1-x0+1)*256),np.float32)
for x in range(x0,x1+1):
    for y in range(y0,y1+1):
        d=urllib.request.urlopen(f'https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{Z}/{x}/{y}.png',timeout=30).read()
        a=np.array(Image.open(io.BytesIO(d)).convert('RGB')).astype(np.float32)
        big[(y-y0)*256:(y-y0+1)*256,(x-x0)*256:(x-x0+1)*256]=a[...,0]*256+a[...,1]+a[...,2]/256-32768
px0=int((tx(W)-x0)*256);px1=int((tx(E_)-x0)*256);py0=int((ty(N)-y0)*256);py1=int((ty(S)-y0)*256)
h=big[py0:py1,px0:px1];print(h.shape,h.min(),h.max())
np.save('h.npy',h)
json.dump(dict(W=W,E=E_,S=S,N=N,shape=h.shape,min=float(h.min()),max=float(h.max())),open('h.json','w'))
Image.fromarray(((h-h.min())/(h.max()-h.min())*255).astype(np.uint8)).save('h.png')
