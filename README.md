# Bitki Hastalıkları Tespit Modeli

Bu proje, bitki hastalıklarını tespit etmek için eğitilmiş bir YOLOv8 modelini içermektedir. Model, çeşitli bitki hastalıklarını görüntülerden tespit edebilmektedir.

## Kurulum

1. Gerekli Python paketlerini yükleyin:
```bash
pip install -r requirements.txt
```

2. Model dosyasını (`best.pt`) `models` klasörüne yerleştirin.

## Kullanım

### Görüntü Üzerinde Tespit

Tek bir görüntü üzerinde tespit yapmak için:

```bash
python src/detect.py --source images/test.jpg
```

### Parametreler:
- `--source`: Test edilecek görüntü veya görüntülerin yolu
- `--weights`: Model ağırlık dosyasının yolu (varsayılan: models/best.pt)
- `--conf`: Güven eşiği (varsayılan: 0.25)

### Gerçek Zamanlı Tespit

Kamera üzerinden gerçek zamanlı tespit için:

```bash
python src/detect_realtime.py
```

### Parametreler:
- `--device`: Kamera aygıt numarası (varsayılan: 0)
- `--conf`: Güven eşiği (varsayılan: 0.25)

Programdan çıkmak için 'q' tuşuna basın.

## Model Hakkında

Bu model YOLOv8 mimarisi kullanılarak eğitilmiştir. Model bitki hastalıklarını tespit etmek üzere özel olarak eğitilmiştir.

Model aşağıdaki sınıfları tespit edebilmektedir:
- `bacterial_spot`: Bakteriyel leke hastalığı
- `early_blight`: Erken yanık hastalığı
- `health`: Sağlıklı bitki
- `late_blight`: Geç yanık hastalığı

## Lisans

Bu proje MIT lisansı altında lisanslanmıştır. Detaylar için [LICENSE](LICENSE) dosyasına bakınız.