import os

import cv2
import numpy as np

# 8-bit işaretsiz tam sayı (0-255 aralığı) örnekleri oluşturulur
a = np.uint8([[250]])
b = np.uint8([[20]])

print("=" * 55)
print(" ARİTMETİK TUZAĞI")
print("=" * 55)
# NumPy toplama işlemi mod 256 mantığıyla çalışır: (250 + 20) % 256 = 14
print("  NumPy   : 250 + 20 = " + str(int((a + b)[0][0])).rjust(3)
      + "   <- TAŞTI, başa döndü!")
# OpenCV (cv2.add) doymuş (saturated) toplama yapar: 255 üstü 255'e sabitlenir
print("  cv2.add : 250 + 20 = " + str(int(cv2.add(a, b)[0][0])).rjust(3)
      + "   <- DOYDU, 255'te kaldı")
print("\n  Kural: Görüntü aritmetiğinde cv2.add / cv2.subtract kullanın.\n")


def filigran_uret(genislik, yukseklik):
    """Verilen boyutlarda siyah zemin üzerine filigran katmanı çizer."""
    # (yükseklik, genişlik, 3 kanal BGR) boyutunda siyah boş görüntü üretilir
    kat = np.zeros((yukseklik, genislik, 3), dtype=np.uint8)

    # Ekranın alt kısmına dolu dikdörtgen şerit çizilir (-1: içi dolu)
    cv2.rectangle(kat, (0, yukseklik - 46), (genislik, yukseklik),
                  (40, 20, 10), -1)

    # Alt şeride atölye/ders başlığı yazılır
    cv2.putText(kat, "IYC Tech Workshop  |  Bilgisayarli Goru",
                (12, yukseklik - 16), cv2.FONT_HERSHEY_SIMPLEX,
                0.6, (255, 220, 120), 2)

    # Sağ üst köşeye isim ve altına yatay çizgi eklenir
    cv2.putText(kat, "Ali Cetinkaya", (genislik - 230, 34),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (120, 220, 255), 2)
    cv2.line(kat, (genislik - 232, 44), (genislik - 40, 44),
             (120, 220, 255), 2)

    return kat


def canli_filigran(kaynak=0):
    """Kamera veya video dosyasından görüntü okuyup canlı filigran ve parlaklık uygular."""
    kap = cv2.VideoCapture(kaynak)

    # Kamera açılamazsa yedek video dosyasına geçilir
    if not kap.isOpened():
        print("[!] Kamera açılamadı. Video dosyası deneniyor...")
        kap = cv2.VideoCapture("veri/video/ornek.mp4")
        if not kap.isOpened():
            print("[!] Görüntü kaynağı bulunamadı.")
            return

    # Kaynaktan ilk kare okunarak çözünürlük doğrulanır
    ok, kare = kap.read()
    if not ok:
        print("[!] Kare okunamadı.")
        return

    # Kare sabit boyuta getirilir ve filigran katmanı bu boyuta göre üretilir
    kare = cv2.resize(kare, (640, 480))
    h, w = kare.shape[:2]
    filigran = filigran_uret(w, h)

    saydamlik = 0.65  # Filigran ağırlığı (0.0 - 1.0 arası)
    parlaklik = 0     # Anlık parlaklık ofseti (-100 ile +100 arası)

    print("""
    ------------------------------------------------------
     KONTROLLER
       + / -   : filigran saydamlığı
       w / s   : parlaklık artır / azalt  (cv2.add)
       k       : kareyi 'ciktilar/' klasörüne kaydet
       q       : çık
    ------------------------------------------------------
    """)

    sayac = 0  # Kaydedilen ekran görüntülerine sıra numarası vermek için sayaç
    while True:
        ok, kare = kap.read()

        # Video dosyası bittiyse başa sarılır; canlı yayında kare atlanır
        if not ok:
            kap.set(cv2.CAP_PROP_POS_FRAMES, 0)
            continue

        kare = cv2.resize(kare, (w, h))

        # Webcam görüntüsünü ayna etkisiyle daha doğal göstermek için yatay çevirir
        if kaynak == 0:
            kare = cv2.flip(kare, 1)

        # Parlaklık değeri sıfırdan farklıysa tüm piksellere sabit değer eklenir/çıkarılır
        if parlaklik != 0:
            sabit = np.full(kare.shape, abs(parlaklik), dtype=np.uint8)
            kare = cv2.add(kare, sabit) if parlaklik > 0 \
                else cv2.subtract(kare, sabit)

        # Kare ve filigranı ağırlıklı olarak birleştirir: kare*1.0 + filigran*saydamlik + 0
        sonuc = cv2.addWeighted(kare, 1.0, filigran, saydamlik, 0)

        # Güncel saydamlık ve parlaklık değerlerini sol üste yazar
        cv2.putText(sonuc, "saydamlik=" + format(saydamlik, ".2f")
                    + "  parlaklik=" + format(parlaklik, "+d"),
                    (12, 26), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (0, 255, 255), 2)

        # İşlenmiş görüntüyü pencerede gösterir
        cv2.imshow("2. Ders - Canli Filigran", sonuc)

        # Klavye girdisini 1 ms bekler ve alt 8 bitini alır
        tus = cv2.waitKey(1) & 0xFF
        if tus == ord("q"):
            break
        elif tus in (ord("+"), ord("=")):
            saydamlik = min(1.0, saydamlik + 0.05)
        elif tus == ord("-"):
            saydamlik = max(0.0, saydamlik - 0.05)
        elif tus == ord("w"):
            parlaklik = min(100, parlaklik + 5)
        elif tus == ord("s"):
            parlaklik = max(-100, parlaklik - 5)
        elif tus == ord("k"):
            os.makedirs("ciktilar", exist_ok=True)
            ad = "ciktilar/filigranli_" + str(sayac).zfill(3) + ".jpg"
            cv2.imwrite(ad, sonuc)
            print("  [✓] Kaydedildi: " + ad)
            sayac += 1

    # Kaynakları ve OpenCV pencerelerini serbest bırakır
    kap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    canli_filigran(0)