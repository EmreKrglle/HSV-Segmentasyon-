# Görüntü Segmentasyonu: HSV Renk Uzayında K-Means Algoritması

Bu proje, bir görüntüyü HSV (Hue, Saturation, Value) renk uzayında K-Means kümeleme algoritması kullanarak bölümlendiren (segment eden) bir Python uygulamasıdır. Algoritma, özellikle renk temelli segmentasyon gerektiren durumlarda etkili bir çözüm sunar.

## Proje Yapısı

Proje, kodun okunabilirliğini ve modülerliğini artırmak amacıyla aşağıdaki klasör yapısına göre düzenlenmiştir:

- `main.py`: Projenin ana betiği. Tüm modülleri bir araya getirerek ana iş akışını çalıştırır.
- `src/`: Kaynak kodun bulunduğu ana klasör.
  - `preprocessing/`: Görüntü ön işleme (yükleme, yeniden boyutlandırma) fonksiyonları.
  - `clustering/`: K-Means algoritması ve centroid seçimi ile ilgili fonksiyonlar.
  - `visualization/`: Veri ve sonuçların görselleştirilmesi için kullanılan fonksiyonlar (3D plot, görüntü gösterimi).
  - `output/`: Segmentasyon sonuçlarını oluşturan ve kaydeden modül.
- `data/`: Giriş görüntülerinin saklandığı klasör.
- `requirements.txt`: Projenin çalışması için gerekli kütüphaneleri içerir.

## Özellikler

- **HSV Renk Uzayı**: Renk temelli analizler için RGB'ye göre daha sezgisel olan HSV renk uzayı kullanılır. Özellikle **Hue** bileşeninin dairesel yapısı, mesafe hesaplamalarında özel olarak ele alınır.
- **Akıllı Centroid Seçimi**: K-Means algoritması başlamadan önce, en sık rastlanan renkleri bularak ve ardından mevcut centroid'lerden en uzak olanı seçerek daha iyi bir başlangıç noktası belirler.
- **Performans Odaklı**: Büyük görüntüler, performansı artırmak için otomatik olarak yeniden boyutlandırılır.
- **Görselleştirme**: Pixellerin 3D HSV uzayındaki dağılımı ve centroid'lerin konumu, Matplotlib ile interaktif olarak görselleştirilir.

## Kurulum ve Çalıştırma

1.  Proje klasörünü yerel makinenize klonlayın:
    ```bash
    git clone [https://github.com/KULLANICI_ADINIZ/PROJE_ADINIZ.git](https://github.com/KULLANICI_ADINIZ/PROJE_ADINIZ.git)
    cd PROJE_ADINIZ
    ```
2.  Gerekli Python kütüphanelerini kurun:
    ```bash
    pip install -r requirements.txt
    ```
3.  `data/` klasörüne işlemek istediğiniz `1.jpeg` adında bir resim ekleyin.
4.  Ana betiği çalıştırın:
    ```bash
    python main.py
    ```

## Örnek Çıktılar

<p align="center">
  <img src="https://via.placeholder.com/600x300.png?text=Orijinal+ve+Segmentli+G%C3%B6r%C3%BCnt%C3%BC+Resim+Yeri" alt="Original and Segmented Image" width="600"/>
  <br>
  <em>Sol: Orijinal Görüntü | Sağ: Segmentli Görüntü</em>
</p>

<p align="center">
  <img src="https://via.placeholder.com/600x400.png?text=3D+HSV+G%C3%B6rselle%C5%9Ftirme+Resim+Yeri" alt="3D HSV Plot" width="600"/>
  <br>
  <em>3D HSV Renk Uzayında Piksel Dağılımı ve Centroid'ler</em>
</p>

## Kullanılan Kütüphaneler

- **NumPy**: Sayısal işlemler ve dizi manipülasyonu için.
- **Pandas**: Veri manipülasyonu ve binleme işlemleri için.
- **OpenCV (cv2)**: Görüntü işleme görevleri için.
- **Matplotlib**: Veri ve sonuç görselleştirme için.