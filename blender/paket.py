# Çizilen kareleri sayfa yapıp index.html içine koyar: python3 paket.py <ad>=<klasör>/<önek> ...
import sys,io,base64,re,os
from PIL import Image
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','index.html');h=open(D).read()
def veri(im,q): b=io.BytesIO();im.save(b,'WEBP',quality=q,method=6,alpha_quality=90);return 'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
m=re.search(r'/\*BLR\*/(.*?)/\*BLR\*/',h,re.S);V=dict(re.findall(r"^(\w+):(\[.*\]),$",m.group(1),re.M))
for a in sys.argv[1:]:
    ad,on=a.split('=');S=[]
    if '#' in on:   # hareketli resim: kareler yan yana
        K=[Image.open(on.replace('#',str(i))).convert('RGBA') for i in range(99) if os.path.exists(on.replace('#',str(i)))];n=K[0].width;t=Image.new('RGBA',(n*len(K),n));[t.paste(k,(i*n,0)) for i,k in enumerate(K)];V[ad]="['"+veri(t,86)+"']";print(ad,len(V[ad])//1024,'KB');continue
    if on.endswith('.png'): V[ad]="['"+veri(Image.open(on).convert('RGBA'),66 if ad.startswith('sahne') else 86)+"']";print(ad,len(V[ad])//1024,'KB');continue   # tek resim (kale, yapı)
    for e in('','_m'):
        if not os.path.exists(on+'_b'+e+'.png') and (e or not os.path.exists(on+'_0d.png')): S+=[None,None];continue   # maskesiz model
        K=[Image.open('%s_%d%s%s.png'%(on,ev,k,e)).convert('RGBA') for ev in(0,1) for k in 'd1234v' if os.path.exists('%s_%d%s%s.png'%(on,ev,k,e))];n=K[0].width;t=Image.new('RGBA',(n*6,n*(len(K)//6)))
        for i,k in enumerate(K): t.paste(k,(i%6*n,i//6*n))
        b=on+'_b'+e+'.png';S+=[(t,e),(Image.open(b).convert('RGBA'),e) if os.path.exists(b) else None]
    S=[S[0],S[2],S[1],S[3]];V[ad]='['+','.join("'"+(veri(i[0].convert('RGB') if i[1] else i[0],35 if i[1] else 84) if i else '')+"'" for i in S)+']';print(ad,len(V[ad])//1024,'KB')
y='/*BLR*/const BLR={\n'+''.join(k+':'+v+',\n' for k,v in V.items())+'};/*BLR*/'
open(D,'w').write(h[:m.start()]+y+h[m.end():])
