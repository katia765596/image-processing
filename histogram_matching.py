from PIL import Image
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm

filename=input('изображения: ')
r=np.array(Image.open(filename).convert('L'))
mu=float(input('нормальное: математическое ожидание mu: '))
D=float(input('нормальное: дисперсия: '))
lam=float(input('экспоненциальное: lambda: '))
a=float(input('Коши: центр a: '))
gamma=float(input('Коши: масштаб gamma: '))
if not np.all(np.isfinite([mu,D,lam,a,gamma])) or D<=0 or lam<=0 or gamma<=0:
    raise ValueError('дисперсия, lambda и gamma должны >0 и конечны')
hist=np.bincount(r.ravel(), minlength=256)
p=hist/r.size
F=np.cumsum(p)
u=(F-p/2)[r]
normal=norm.ppf(u,loc=mu,scale=np.sqrt(D))
exponential=-np.log(1-u)/lam
cauchy=a+gamma*np.tan(np.pi*(u-0.5))
normal=np.round(np.clip(normal,0,255)).astype(np.uint8)
exponential=np.round(np.clip(exponential,0,255)).astype(np.uint8)
cauchy=np.round(np.clip(cauchy,0,255)).astype(np.uint8)
images=[r,normal,exponential,cauchy]
titles=['оригинал','нормальное','экспоненциальное','Коши']
print('среднее после нормального преобразования:',normal.mean())
print('дисперсия:',normal.var())
plt.figure(figsize=(15,7))
for i in range(4):
    plt.subplot(2,4,i + 1)
    plt.imshow(images[i],cmap='gray',vmin=0,vmax=255)
    plt.title(titles[i])
    plt.axis('off')
    plt.subplot(2,4,i+5)
    h=np.bincount(images[i].ravel(),minlength=256)
    plt.bar(range(256),h,width=1)
    plt.xlim(-0.5,255.5)
    plt.xlabel('яркость')
    plt.ylabel('количество пикселей')
plt.tight_layout()
plt.savefig('5_res.png', dpi=150)
plt.show()
