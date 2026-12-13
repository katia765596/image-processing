from PIL import Image
import numpy as np
import matplotlib.pyplot as plt

img=Image.open('image.png').convert('L')
r=np.array(img,dtype=float)
M=255
b=float(input('порог: '))
A=float(input('граница начала: '))
B=float(input('граница конца: '))
negative=M-r
th=np.where(r<b,0,M)
C=M/np.log(1+M)
log=C*np.log(1+r)
y1=float(input('степень для гаммы: '))
y2=float(input('степень для гаммы: '))
gamma1=M*(r/M)**y1
gamma2=M**(r/M)**y2
contrast=np.clip(M*(r-A)/(B-A),0,M)
r1=np.where((r>=A)&(r<=B),M,0)
r2=np.where((r>=A)&(r<=B),M,r)
images=[r,negative,th,log,gamma1,gamma2,contrast,r1,r2]
titles=['оригинал (в оттенках серого)','негатив','порог b',
          'логарифмическое', 'гамма1','гамма2','увеличение контраста','выделение диапазона','выделение с оставлением исходной']
plt.figure(figsize=(16,9))
for i in range(len(images)):
    plt.subplot(3,3,i+1)
    plt.imshow(images[i],cmap='gray',vmin=0,vmax=255)
    plt.title(titles[i])
    plt.axis('off')
plt.tight_layout()
plt.savefig('3_res.png',dpi=150)
plt.show()
