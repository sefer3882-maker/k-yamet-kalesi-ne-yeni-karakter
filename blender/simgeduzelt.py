# simge.py çıktısını kareyi dolduracak şekilde kırpar, karanlık olanı parlatır, TUM sırasıyla 0.png,1.png... yazar: python3 simgeduzelt.py <kaynak> <hedef>
import sys,re,os
from PIL import Image,ImageStat
T=re.search(r"^TUM='([^']*)",open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'simge.py')).read(),re.M).group(1).split();os.makedirs(sys.argv[2],exist_ok=True)
for i,n in enumerate(T):
    a=Image.open('%s/%s.png'%(sys.argv[1],n)).convert('RGBA');b=a.getchannel('A').point(lambda v:255*(v>40)).getbbox();w=max(b[2]-b[0],b[3]-b[1])+2;x=(b[0]+b[2]-w)//2;y=(b[1]+b[3]-w)//2
    a=a.crop((x,y,x+w,y+w)).resize((88,88),Image.LANCZOS);al=a.getchannel('A');l=ImageStat.Stat(a.convert('L'),al.point(lambda v:255*(v>128))).mean[0];g=1 if l>=135 else max(.56,(l/135)**.62)
    if g<1: r=[c.point(lambda v:round(255*(v/255)**g)) for c in a.split()[:3]];a=Image.merge('RGBA',r+[al])
    a.save('%s/%d.png'%(sys.argv[2],i))
