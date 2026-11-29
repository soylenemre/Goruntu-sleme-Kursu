import cv2  # OpenCV kütüphanesi
import numpy as np  # NumPy'ye artık np olarak erişebiliriz

YOL = "resim/renk.gif"  # Resim yolu
gorsel = cv2.imread(YOL)  # Yolun içerisindeki renk.gif'i okuyacak

if gorsel is None:
    print("Görsel dosyası boş, siyah tuval oluşturuluyor...")
    # gorsel = np.zeros((satir, sutun, kanal), dtype=np.uint8)
    gorsel = np.zeros((300, 400, 3), dtype=np.uint8)
    cv2.rectangle(gorsel, (50, 50), (350, 250), (0, 165, 255), -1)  # Turuncu dolu dikdörtgen
    # cv2.circle(gorsel, (200, 150), 60, (255, 0, 0))  # Mavi
    cv2.circle(gorsel, (200, 150), 60, (0, 255, 0))  # Yeşil

# Resmin künyesini elde etme (if bloğunun dışında olmalı)
yukseklik, genislik, kanal = gorsel.shape

print("Görselin boyutları:", gorsel.shape)
print("Görselin yüksekliği:", yukseklik)
print("Görselin genişliği:", genislik)
print("Görselin kanal sayısı:", kanal)

cv2.imshow("1.Gorsel:", gorsel)
cv2.waitKey(0)
cv2.destroyAllWindows()  # Bir tuşa basıldığında tüm pencereleri kapatır