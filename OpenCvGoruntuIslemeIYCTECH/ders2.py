import cv2  # OpenCV kütüphanesi
import numpy as np  # NumPy Matematiksel Matris Kütüphanesi


def resim_alma():
    YOL = "resim/renk.gif"  # Önce yol tanımlanmalı
    gorsel = cv2.imread(YOL)  # Sonra okunmalı

    if gorsel is None:
        print("Görsel dosyası boş, siyah tuval oluşturuluyor...")
        gorsel = np.zeros((300, 400, 3), dtype=np.uint8)
        cv2.rectangle(gorsel, (50, 50), (350, 250), (0, 165, 255), -1)  # Turuncu dolu dikdörtgen
        cv2.circle(gorsel, (200, 150), 60, (0, 255, 0))  # Yeşil

    # Resmin künyesini elde etme (resim_alma fonksiyonunun içinde olmalı)
    yukseklik, genislik, kanal = gorsel.shape

    print("Görselin boyutları:", gorsel.shape)
    print("Görselin yüksekliği:", yukseklik)
    print("Görselin genişliği:", genislik)
    print("Görselin kanal sayısı:", kanal)

    cv2.imshow("1.Gorsel:", gorsel)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


def kamera_alma():
    print("Kamera fonksiyonu çalışmaya başladı...")
    kamera = cv2.VideoCapture(0)
    if not kamera.isOpened():
        print("Kamera Çalışmadı!!!")
        return

    while True:
        ok, kare = kamera.read()
        if not ok:
            break
        kare = cv2.resize(kare, (400, 300))  # Karenin boyutunu 400x300 yapar
        kare = cv2.flip(kare, 1)  # Ayna görüntüsü (yatay çevirme)
        cv2.imshow("Kamera Calisiyor", kare)

        if cv2.waitKey(1) & 0xFF == ord("q"&&"Q"):  # 'q' tuşuna basıldığında çıkar
            break

    kamera.release()
    cv2.destroyAllWindows()

#def video_alma():

if __name__ == "__main__": #main fonksiyon ana başlangıç fonksiyonu
    print("Görüntü İşleme Workshop--> Resim Video Kamera Uygulaması")
    resim_alma()
    # video_alma()  # Henüz tanımlanmadığı için geçici olarak kapatıldı
    kamera_alma()