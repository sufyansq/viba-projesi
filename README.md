# Bilgisayar Ağlarında En Kısa Yol Algoritmaları

Bir bilgisayar ağında (yönlendiriciler arası gecikme = kenar ağırlığı, ms) iki yönlendirici
arasındaki en düşük gecikmeli güzergâhı **Dijkstra** ve **Bellman-Ford** algoritmalarıyla
bulan, sonuçları ve çalışma sürelerini karşılaştıran Python projesi.

> NetworkX yalnızca çizim için kullanılır; en kısa yol algoritmaları sıfırdan yazılmıştır.

## Gereksinimler

- Python 3.9 veya üzeri
- `networkx`, `matplotlib` (bkz. `requirements.txt`)


## Kurulum

### Windows

```bash
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
```

### Linux / macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Sanal ortam kullanımı isteğe bağlıdır. Gerekli kütüphaneler mevcut Python ortamına da kurulabilir.


## Çalıştırma

### Ana program (menü)

```bash
python main.py
```

Menü:

| Seçenek | İşlev |
|---------|-------|
| 1 | Aktif ağdaki düğümleri ve bağlantıları listeler |
| 2 | Kaynak ve hedef seçtirir; her iki algoritmanın güzergâhını, toplam maliyetini ve ortalama çalışma süresini (1000 çalıştırma) gösterir; isterseniz yolu çizer |
| 3 | Ağı çizer |
| 4 | Ağı değiştirir: örnek ağ (R1–R10), kitap örneği (A–G) veya rastgele ağ |
| 0 | Çıkış |


Kaynak/hedef olarak düğüm adı (`R1`, `r10`, büyük-küçük harf fark etmez) veya listedeki sıra numarası girilebilir.
Geçersiz düğüm adları, özel sayısal karakterler ve geçerli aralığın dışındaki değerler reddedilir. Hatalı girişlerde program kapanmaz ve kullanıcıdan yeniden giriş yapması istenir.
Oluşturulan grafik `en_kisa_yol.png` dosyasına kaydedilir. Grafik arayüzünü destekleyen ortamlarda çizim ayrıca ekranda gösterilir.

### Testler

```bash
python test.py            # iki algoritmanın doğruluk ve karşılaştırma testleri
python test_dijkstra.py   # Dijkstra için ek kontroller
```

#### Test ve Doğrulama Sonuçları

Son entegrasyon ve hata düzeltmelerinin ardından proje yeniden test edilmiştir.

| Test ve Kontrol | Sonuç |
|---|---|
| Python sözdizimi kontrolü | Başarılı |
| Genel algoritma testleri | 14/14 |
| Dijkstra kontrolleri | 44/44 |
| Geçersiz kullanıcı girişleri | Başarılı |
| Eşit maliyetli yollar | Başarılı |
| Negatif döngü kontrolü | Başarılı |
| Ulaşılamayan düğümler | Başarılı |
| Rastgele ağ testleri | Başarılı |
| Ağ ve yol görselleştirmesi | Başarılı |
| Başarılı test çıkış kodu | 0 |

Toplam 58 otomatik test ve kontrol başarıyla tamamlanmıştır.

Dijkstra testlerinde herhangi bir başarısızlık oluşması durumunda program 1 çıkış kodu döndürecek şekilde düzenlenmiştir.


### Performans testi

```bash
python benchmark.py          # 10, 50, 100, 500 düğümlü ağlarda süre tablosu
python benchmark.py --plot   # ek olarak benchmark_sonuc.png grafiği üretir
```

## Dosyalar

| Dosya | Açıklama |
|-------|----------|
| `graph.py` | Ağ modeli (sözlük), girdi kontrolü, örnek topolojiler, rastgele ağ üretimi |
| `dijkstra.py` | Dijkstra (heapq ile) |
| `bellman_ford.py` | Bellman-Ford (erken durma ve negatif döngü kontrolü ile) |
| `main.py` | Komut satırı menüsü ve entegrasyon |
| `visualize.py` | NetworkX + Matplotlib ile ağ ve yol çizimi |
| `test.py`, `test_dijkstra.py` | Testler |
| `benchmark.py` | Performans karşılaştırması |
| `ekran_goruntuleri/` | Rapor için örnek çıktılar |


## Veri Yapısı ve Örnek Kullanım

Ağ, komşuluk sözlüğü (adjacency dictionary) kullanılarak modellenmiştir. Kenar ağırlıkları yönlendiriciler arasındaki gecikmeyi milisaniye cinsinden temsil eder.

```python
from graph import create_sample_network
from dijkstra import dijkstra
from bellman_ford import bellman_ford

graph = create_sample_network()

dijkstra_path, dijkstra_cost = dijkstra(graph, "R1", "R10")
bellman_path, bellman_cost = bellman_ford(graph, "R1", "R10")

print(dijkstra_path, dijkstra_cost)
print(bellman_path, bellman_cost)
```

Her iki algoritma `(path, cost)` biçiminde sonuç döndürür.

Hedef düğüme ulaşılabilecek bir yol yoksa `([], float("inf"))` döndürülür.


## Örnek Uygulama Sonucu

Örnek ağ üzerinde R1 kaynak, R10 hedef yönlendirici olarak seçildiğinde:

| Özellik | Dijkstra | Bellman-Ford |
|---|---|---|
| Kaynak | R1 | R1 |
| Hedef | R10 | R10 |
| Güzergâh | R1 → R3 → R6 → R9 → R10 | R1 → R3 → R6 → R9 → R10 |
| Toplam maliyet | 17 ms | 17 ms |

Her iki algoritma da aynı minimum toplam maliyeti hesaplamaktadır. Eşit maliyetli alternatif güzergâhlar bulunabilir.

Çalışma süreleri kullanılan donanıma, Python sürümüne ve çalışma ortamına göre değişebilir.

### En Kısa Yol Görselleştirmesi

![R1-R10 En Kısa Yol](ekran_goruntuleri/02_yol_R1_R10.png)


## Son Düzeltmeler

- Geçersiz sayısal düğüm girişlerinde programın çökmesi engellenmiştir.
- Sayısal girişlerin doğrulanması iyileştirilmiştir.
- Başarısız Dijkstra testleri için çıkış kodu düzenlenmiştir.
- Mevcut algoritmalar ve proje mimarisi korunmuştur.
- Entegrasyon sonrasında tüm otomatik testler yeniden çalıştırılmıştır.

## Proje Raporu

Projenin akademik raporu; ağ modelini, algoritmaların çalışma prensiplerini, karmaşıklık analizlerini, doğruluk testlerini, performans karşılaştırmalarını ve görselleştirme sonuçlarını içermektedir.

[Proje Raporu (Word)](Proje_Raporu_Birlesik.docx)

## GitHub Deposu

Projenin kaynak kodları ve geliştirme geçmişi:

https://github.com/sufyansq/viba-projesi
