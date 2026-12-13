from PIL import Image
import numpy as np
import matplotlib.pyplot as plt

def a(r, b):
    return np.abs(r.astype(int)-b)<=2
img=Image.open('image.png')
print('формат:',img.format)
print('размер:',img.size)
print('цветовая модель:',img.mode)
print('количество каналов:',len(img.getbands()))
rgb=np.array(img.convert('RGB'))
r=np.array(img.convert('L'))
print('размер массива яркостей:',r.shape)
print('тип элемена:',r.dtype)
print('мин. яркость:',r.min())
print('макс яркость:',r.max())
b=int(input('введите b от 0 до 255: '))
mask=a(r,b)
print('количество найденных пикселей:',
      np.count_nonzero(mask))
h=rgb.copy()
h[mask]=[255, 0, 0]
plt.figure(figsize=(15,5))
plt.subplot(1,3,1)
plt.imshow(rgb)
plt.title('исходное изображение')
plt.axis('off')
plt.subplot(1,3,2)
plt.imshow(mask, cmap='gray', vmin=0, vmax=1)
plt.title(f'области: |z - {b}| <= 2')
plt.axis('off')
plt.subplot(1,3,3)
plt.imshow(h)
plt.title('найденные области')
plt.axis('off')
plt.tight_layout()
plt.show()
