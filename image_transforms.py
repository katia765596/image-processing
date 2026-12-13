from PIL import Image
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

filename=Path('image.png')
img=Image.open(filename).convert('RGB')
r=np.array(img)
gray=np.array(img.convert('L'))
H,W=gray.shape
negative=255-r
rotated = np.rot90(r)
x1,x2=W//4,3*W//4
y1,y2=H//4,3*H//4
cropped=r[y1:y2,x1:x2]
b=int(input('введите b от 0 до 255: '))
th=r.copy()
th[gray<b]=[0,0,0]
images=[r,negative,gray,rotated,cropped,th]
titles=['оригинал','негатив','оттенки серого','поворот на 90°','обрезание',f'порог b = {b}']
names = ['original','negative','gray','rotated','cropped','th']
plt.figure(figsize=(12,8))
for i in range(6):
    plt.subplot(2,3,i+1)
    plt.imshow(images[i],cmap='gray',vmin=0,vmax=255)
    plt.title(titles[i])
    plt.axis('off')
    if i!=0:
        out=filename.with_name(filename.stem+'_'+names[i]+'.png')
        Image.fromarray(images[i]).save(out)
plt.tight_layout()
plt.show()
