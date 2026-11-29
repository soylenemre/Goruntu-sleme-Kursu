import os

import cv2 # OpenCV kütüphanesi
import numpy as np


def islem_uygula(kare):
    gri = cv2.cvtColor(kare, cv2.COLOR_BGR2GRAY)
    # Kameradan gelen renkli görüntüyü gri tonlamalı görüntüye dönüştürür.
    # BGR: Mavi, Yeşil, Kırmızı renk sıralaması.
    # GRAY: Görüntüyü siyah-beyaz tonlara dönüştürür.
    gri = cv2.GaussianBlur(gri, (5, 5), 0)
    # Görüntüye Gaussian bulanıklaştırma uygular.
    # (5, 5): Bulanıklaştırma için kullanılan çekirdek boyutudur.
    # 0: Sigma değerinin otomatik hesaplanmasını sağlar.
    # Bu işlem görüntüdeki küçük gürültüleri azaltır.

    kenar = cv2.Canny(gri, 80, 160) # Canny algoritması ile görüntüdeki kenarları tespit eder. 80 alt eşik deger,100 üst eşik değer.
   
    renkli_kenar = np.zeros_like(kare) #ekrandaki görüntüyle aynı boyutta ve aynı veri türünde tamamen siyah renkli alan oluştur.
   # zeros_like(): Verilen dizinin boyutlarını ve veri tipini korur.
   
    renkli_kenar[:, :, 1] = kenar 
    # Oluşturulan siyah görüntünün sadece yeşil renk kanalına
    # Canny algoritmasından gelen kenar görüntüsünü yerleştirir.
    # [:, :, 1] ifadesi bütün satırları, bütün sütunları
    # ve 1 numaralı kanalı (yeşil) temsil eder.
    # Böylece kenarlar yeşil renkte görünür.

    return cv2.addWeighted(kare, 0.85, renkli_kenar, 0.9, 0) #degerleri bütünleştirip return yapar


def kaydet(kaynak=0, sure_sn=10, cikti="ciktilar/islenmis_video.mp4"):
    kap = cv2.VideoCapture(kaynak) # Görüntü kaynağını kamera açar
    if not kap.isOpened(): #kamera kaynağı açık değilse 
        print("[!] Kaynak açılamadı, video dosyası deneniyor...")
        kap = cv2.VideoCapture("veri/video/ornek.mp4")  # Yedek video dosyasını açar
        if not kap.isOpened(): # Yedek dosya da açılamazsa
            print("[!] Hiçbir görüntü kaynağı bulunamadı.")
            return

    genislik = int(kap.get(cv2.CAP_PROP_FRAME_WIDTH)) # Kare genişliğini alır
    yukseklik = int(kap.get(cv2.CAP_PROP_FRAME_HEIGHT)) # Kare yüksekliğini alır
    fps = kap.get(cv2.CAP_PROP_FPS) # fpsi alır
    if not fps or fps <= 1: #
        fps = 20.0

    os.makedirs(os.path.dirname(cikti), exist_ok=True) # Çıktı klasörü yoksa oluşturur

    kodek = cv2.VideoWriter_fourcc(*"mp4v") # MP4 video sıkıştırma kodeğini belirler
    yazici = cv2.VideoWriter(cikti, kodek, fps, (genislik, yukseklik))

    if not yazici.isOpened():
        print("[!] Yazıcı açılamadı. 'XVID' + .avi deneyin.")
        kap.release()
        return

    hedef_kare = int(fps * sure_sn) # Toplam kaydedilecek kare sayısını hesaplar
    print("\n    ------------------------------------------------------\n"
          + "     KAYIT BAŞLIYOR\n"
          + "       Çözünürlük : " + str(genislik) + " x " + str(yukseklik) + "\n" #çözünürlüğü terminale yazar
          + "       FPS        : " + format(fps, ".1f") + "\n" 
          + "       Süre       : ~" + str(sure_sn) + " sn  ("
          + str(hedef_kare) + " kare)\n"
          + "       Dosya      : " + cikti + "\n"
          + "       'q' ile erken bitirebilirsiniz.\n"
          + "    ------------------------------------------------------\n")

    sayac = 0
    while sayac < hedef_kare:
        ok, kare = kap.read()
        if not ok:
            break

        islenmis = islem_uygula(kare)

        cv2.circle(islenmis, (genislik - 34, 30), 10, (0, 0, 255), -1) # Sağ üste kırmızı kayıt noktası çizer
        cv2.putText(islenmis, "REC", (genislik - 100, 38),  # Kayıt noktası yanına REC metni ekler
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)

        yazici.write(islenmis)
        sayac += 1

        oran = sayac / hedef_kare
        dolu = int(oran * 30)
        print("\r  [" + "#" * dolu + "." * (30 - dolu) + "] "
              + format(oran * 100, "5.1f") + "%",
              end="", flush=True)

        cv2.imshow("Kayit ediliyor... ('q' ile bitir)", islenmis)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    kap.release()
    yazici.release()
    cv2.destroyAllWindows() #yazılım kapatıldığı zaman bütün degsikenleri siler

    boyut_mb = os.path.getsize(cikti) / (1024 * 1024)
    print("\n\n  [✓] Tamamlandı: " + cikti + "  ("
          + format(boyut_mb, ".2f") + " MB, " + str(sayac) + " kare)")


if __name__ == "__main__":
    kaydet(kaynak=0, sure_sn=10)