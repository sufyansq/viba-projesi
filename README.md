# Bilgisayar Ağlarında En Kısa Yol Algoritmaları

Bir bilgisayar ağında (yönlendiriciler arası gecikme = kenar ağırlığı, ms) iki yönlendirici
arasındaki en düşük gecikmeli güzergâhı **Dijkstra** ve **Bellman-Ford** algoritmalarıyla
bulan, sonuçları ve çalışma sürelerini karşılaştıran Python projesi.

> NetworkX yalnızca çizim için kullanılır; en kısa yol algoritmaları sıfırdan yazılmıştır.

## Gereksinimler

- Python 3.9 veya üzeri
- `networkx`, `matplotlib` (bkz. `requirements.txt`)

## Kurulum

```bash
# (isteğe bağlı) sanal ortam
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

pip install -r requirements.txt
```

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

Kaynak/hedef olarak düğüm adı (`R1`, `r10`, büyük-küçük harf fark etmez) ya da listedeki
sıra numarası girilebilir. Hatalı girişte program kapanmaz, tekrar sorar. Ekranı olmayan
bir ortamda grafik `en_kisa_yol.png` dosyasına kaydedilir.

### Testler

```bash
python test.py            # iki algoritmanın doğruluk ve karşılaştırma testleri
python test_dijkstra.py   # Dijkstra için ek kontroller
```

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

## Veri yapısı

```python
graph = {"R1": {"R2": 4, "R3": 2}, "R2": {"R1": 4, "R3": 1}, ...}   # ağırlık = gecikme (ms)
dijkstra(graph, source, target)      # -> (path, cost)
bellman_ford(graph, source, target)  # -> (path, cost)
# Yol yoksa ([], float("inf")) döner.
```
