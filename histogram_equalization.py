from PIL import Image
import numpy as np
import matplotlib.pyplot as plt

img=Image.open('image.png').convert('L')
r=np.array(img)
H,W=r.shape
M=255
hist=np.bincount(r.ravel(),minlength=256)
p=hist/(H*W)
F=np.cumsum(p)
T=np.round(M*F).astype(np.uint8)
s=T[r]
hist_new=np.bincount(s.ravel(),minlength=256)
Image.fromarray(s).save('image_equalized.png')
plt.figure(figsize=(12, 8))
plt.subplot(2, 2, 1)
plt.imshow(r, cmap='gray', vmin=0, vmax=255)
plt.title('исходное изображение')
plt.axis('off')
plt.subplot(2, 2, 2)
plt.imshow(s, cmap='gray', vmin=0, vmax=255)
plt.title('после эквализации')
plt.axis('off')
plt.subplot(2, 2, 3)
plt.bar(range(256), hist, width=1)
plt.title('исх гистограмма')
plt.xlabel('яркость')
plt.ylabel('количество пикселей')
plt.xlim(-0.5, 255.5)
plt.subplot(2, 2, 4)
plt.bar(range(256), hist_new, width=1)
plt.title('Гистограмма после эквализации')
plt.xlabel('Яркость')
plt.ylabel('Количество пикселей')
plt.xlim(-0.5, 255.5)
plt.tight_layout()
plt.savefig('4_res.png', dpi=150)
plt.show()
