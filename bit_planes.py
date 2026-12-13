from PIL import Image
import numpy as np
import matplotlib.pyplot as plt

filename=input('изображения: ')
r=np.array(Image.open(filename).convert('L'))
s1=r-r%2
s2=r%128
images=[r,s1,s2]
titles=['оригинал','без младшего бита','без старшего бита']
plt.figure(figsize=(15,7))
for i in range(3):
    plt.subplot(2,3,i+1)
    plt.imshow(images[i],cmap='gray',vmin=0,vmax=255)
    plt.title(titles[i])
    plt.axis('off')
    plt.subplot(2,3,i+4)
    hist=np.bincount(images[i].ravel(),minlength=256)
    plt.bar(range(256),hist,width=1)
    plt.xlim(-0.5,255.5)
    plt.xlabel('яркость')
    plt.ylabel('количество пикселей')
plt.tight_layout()
plt.savefig('6_res.png', dpi=150)
plt.show()
