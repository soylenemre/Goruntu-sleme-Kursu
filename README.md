# OpenCV ile Görüntü İşleme – IYCTECH

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-Computer%20Vision-green?logo=opencv&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-Scientific%20Computing-013243?logo=numpy&logoColor=white)

Bu depo, **IYCTECH Görüntü İşleme Workshopu** kapsamında Python, OpenCV ve NumPy kullanarak geliştirdiğim ders uygulamalarını içermektedir.

## Ders İçerikleri

| Ders | Konu Başlıkları ve Uygulamalar |
| :--- | :--- |
| **Ders 1** | Görüntü okuma (`cv2.imread`), dosya bulunamazsa NumPy ile siyah tuval oluşturma (`np.zeros`), temel şekil çizimi (`cv2.rectangle`, `cv2.circle`), görsel boyut ve kanal bilgisi (`shape`) inceleme. |
| **Ders 2** | Fonksiyonel yapı (`resim_alma`, `kamera_alma`), canlı webcam görüntüsü yakalama (`cv2.VideoCapture`), kare boyutlandırma (`cv2.resize`) ve yatay çevirme / ayna efekti (`cv2.flip`). |
| **Ders 3** | Test görseli üretimi, **ROI (İlgi Alanı)** seçimi ve yalnızca ROI bölgesine Gaussian bulanıklaştırma (`cv2.GaussianBlur`), açısal döndürme (`cv2.getRotationMatrix2D`, `cv2.warpAffine`), dijital zoom fonksiyonu ve 2x2 karşılaştırma paneli (`np.hstack`, `np.vstack`). |
| **Ders 4** | Görüntü aritmetiği (NumPy 8-bit taşma tuzağı vs. `cv2.add` / `cv2.subtract` doymuş aritmetik), özel filigran katmanı üretimi, `cv2.addWeighted` ile canlı kamera üzerine saydam filigran ekleme, anlık parlaklık ayarı ve kare kaydetme (`ciktilar/`). |
| **Ders 5** | Gerçek zamanlı kenar tespiti pipeline'ı (Gri tonlama `cv2.cvtColor` → `cv2.GaussianBlur` → `cv2.Canny`), tespit edilen kenarları yeşil renkte canlı görüntüyle harmanlama, `REC` göstergesi ve terminal ilerleme çubuğu ile işlenmiş videoyu MP4 olarak kaydetme (`cv2.VideoWriter`). |

## Etkileşimli Klavye Kontrolleri (Ders 4 & Ders 5)

**Ders 4 (Canlı Filigran):**
- `+` / `-` : Filigran saydamlığını artırır / azaltır
- `w` / `s` : Görüntü parlaklığını artırır / azaltır
- `k` : Mevcut kareyi `ciktilar/` klasörüne kaydeder
- `q` : Uygulamadan çıkar

**Ders 5 (Kenar Tespiti & Video Kayıt):**
- Belirlenen süre boyunca (`10 sn`) işlenmiş görüntüyü `ciktilar/islenmis_video.mp4` olarak kaydeder.
- `q` : Kaydı erken sonlandırır.

## Kullanılan Teknolojiler

- **Python 3**
- **OpenCV (`opencv-python`)**
- **NumPy**

## Kurulum ve Çalıştırma

1. Depoyu klonlayın:
   ```bash
   git clone [https://github.com/soylenemre/OpenCvGoruntuIslemeIYCTECH.git](https://github.com/soylenemre/OpenCvGoruntuIslemeIYCTECH.git)
   cd OpenCvGoruntuIslemeIYCTECH
