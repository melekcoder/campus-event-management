# Campus Event Management System

Bu proje, kampüs içerisindeki öğrenci, kulüp ve etkinlik yönetimini sağlayan modüler bir Python uygulamasıdır.

## Özellikler

- Öğrenci ekleme ve silme (silinen öğrenci kayıtlı olduğu etkinliklerden de çıkarılır)
- Etkinlik oluşturma (aynı etkinlik kodu ve geçersiz kapasite engellenir)
- Oda–tarih–saat çakışma kontrolü
- Etkinlik kaydı ve kayıt iptali (kapasite ve tekrar kayıt kontrolüyle)
- Lambda fonksiyonları ile raporlama: en popüler etkinlikler, en aktif öğrenciler, kulüp istatistikleri

Tüm işlem fonksiyonları başarılı olursa `True`, olmazsa `False` döndürür. Bu sayede sonuçlar testlerle kontrol edilebilir.

## Çalıştırma

Python 3.8 veya üstü yeterlidir, ek kütüphane gerekmez.

```bash
python demo.py
```

## Testler

Testler [pytest](https://pytest.org) ile yazıldı.

```bash
pip install pytest
python -m pytest
```

## Dosya Yapısı

```
campus-event-management/
├── data_store.py     # Ortak veriler: öğrenciler, etkinlikler, rezervasyonlar
├── students.py       # Öğrenci ekleme, silme, listeleme
├── events.py         # Etkinlik oluşturma, kayıt, kayıt iptali
├── reports.py        # Raporlama fonksiyonları
├── demo.py           # Örnek kullanım
├── tests/
│   ├── conftest.py   # Her testten önce verileri sıfırlar
│   └── test_campus.py
└── Rapor.pdf         # Proje raporu
```
