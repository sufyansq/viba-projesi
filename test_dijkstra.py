from graph import create_graph, add_node, create_book_example, create_sample_network
from dijkstra import dijkstra

INF = float("inf")
hatalar = 0


def kontrol(ad, durum):
    global hatalar
    if durum:
        print("OK  ", ad)
    else:
        print("HATA", ad)
        hatalar += 1


def yol_maliyeti(graph, path):
    return sum(graph[a][b] for a, b in zip(path, path[1:]))


def hata_veriyor_mu(graph, source, target):
    try:
        dijkstra(graph, source, target)
    except ValueError:
        return True
    return False


kitap = create_book_example()

beklenen = {"B": 1, "D": 3, "C": 4, "E": 4, "F": 6, "G": 10}
for dugum, maliyet in beklenen.items():
    path, cost = dijkstra(kitap, "A", dugum)
    kontrol(f"kitap A->{dugum} maliyet {maliyet}", cost == maliyet)
    kontrol(f"kitap A->{dugum} yol uc noktalari", path[0] == "A" and path[-1] == dugum)
    kontrol(f"kitap A->{dugum} yol maliyeti tutarli", yol_maliyeti(kitap, path) == cost)

kontrol("kitap A->G yol", dijkstra(kitap, "A", "G") == (["A", "B", "C", "G"], 10))

path, cost = dijkstra(kitap, "A", "E")
kontrol("esit maliyetli yol A->E", cost == 4 and path in (["A", "B", "E"], ["A", "B", "D", "E"]))

kontrol("kaynak = hedef", dijkstra(kitap, "A", "A") == (["A"], 0))
kontrol("cift yonlu G->A maliyet", dijkstra(kitap, "G", "A")[1] == 10)

ayrik = create_book_example()
add_node(ayrik, "X")
kontrol("ulasilamayan dugum", dijkstra(ayrik, "A", "X") == ([], INF))

kontrol("olmayan hedef", hata_veriyor_mu(kitap, "A", "Z"))
kontrol("olmayan kaynak", hata_veriyor_mu(kitap, "Z", "A"))

tek = create_graph()
add_node(tek, "A")
kontrol("tek dugumlu ag", dijkstra(tek, "A", "A") == (["A"], 0))

ag = create_sample_network()
ag_beklenen = {"R2": 3, "R3": 2, "R4": 8, "R5": 10, "R6": 12,
               "R7": 14, "R8": 16, "R9": 15, "R10": 17}
for dugum, maliyet in ag_beklenen.items():
    path, cost = dijkstra(ag, "R1", dugum)
    kontrol(f"ornek ag R1->{dugum} maliyet {maliyet}", cost == maliyet)
    kontrol(f"ornek ag R1->{dugum} yol maliyeti tutarli", yol_maliyeti(ag, path) == cost)

print()
if hatalar == 0:
    print("Tum testler gecti")
else:
    print(hatalar, "test basarisiz")
    raise SystemExit(1)
