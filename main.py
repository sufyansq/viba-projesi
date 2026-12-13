"""Bilgisayar ağlarında en kısa yol: komut satırı arayüzü.

Çalıştırma: python main.py
"""

from time import perf_counter

from graph import (check_node_exists, create_book_example, create_sample_network,
                   generate_random_graph, get_nodes)
from dijkstra import dijkstra
from bellman_ford import bellman_ford
from visualize import can_show, draw_network

REPETITIONS = 1000
OUTPUT_IMAGE = "en_kisa_yol.png"
ALGORITHMS = (("Dijkstra", dijkstra), ("Bellman-Ford", bellman_ford))

NETWORKS = {
    "1": ("Örnek ağ (R1-R10)", create_sample_network),
    "2": ("Kitap örneği (A-G)", create_book_example),
    "3": ("Rastgele ağ", None),
}


def ask(prompt):
    """Girdi alır; Ctrl+D / Ctrl+C durumunda programı düzgünce kapatır."""
    try:
        return input(prompt).strip()
    except (EOFError, KeyboardInterrupt):
        print("\nÇıkılıyor.")
        raise SystemExit(0)


def ask_yes_no(prompt):
    while True:
        answer = ask(prompt + " (e/h): ").lower()
        if answer in ("e", "evet", "y", "yes"):
            return True
        if answer in ("h", "hayır", "hayir", "n", "no"):
            return False
        print("Lütfen 'e' veya 'h' yazın.")


def ask_int(prompt, minimum, maximum):
    while True:
        text = ask(prompt)
        try:
            value = int(text)
        except ValueError:
            print(f"Hata: '{text}' bir tam sayı değil.")
            continue
        if not minimum <= value <= maximum:
            print(f"Hata: değer {minimum} ile {maximum} arasında olmalı.")
            continue
        return value



def ask_node(graph, prompt):
    """Düğüm adını (büyük/küçük harf fark etmez) veya listedeki sırayı kabul eder."""
    nodes = get_nodes(graph)
    lookup = {node.lower(): node for node in nodes}
    while True:
        text = ask(prompt)
        if text.lower() in lookup:
            return lookup[text.lower()]

        if text.isdecimal():
            try:
                index = int(text)
            except ValueError:
                index = 0
            if 1 <= index <= len(nodes):
                return nodes[index - 1]

        print(f"Hata: '{text}' adında bir yönlendirici yok. "
              f"Geçerli düğümler: {', '.join(nodes)} (ad veya 1-{len(nodes)} arası sıra no)")


def count_edges(graph):
    return sum(len(neighbors) for neighbors in graph.values()) // 2


def list_nodes(graph):
    nodes = get_nodes(graph)
    print(f"\nAğda {len(nodes)} yönlendirici ve {count_edges(graph)} bağlantı var:")
    for i, node in enumerate(nodes, 1):
        links = ", ".join(f"{v}({graph[node][v]:g} ms)" for v in get_nodes(graph[node]))
        print(f"  {i:>3}. {node:<5} -> {links if links else '(bağlantı yok)'}")


def run_algorithm(algorithm, graph, source, target):
    """(path, cost, ortalama_süre_ms) döndürür; süre REPETITIONS çalıştırmanın ortalamasıdır."""
    path, cost = algorithm(graph, source, target)  # hata varsa burada fırlar
    start = perf_counter()
    for _ in range(REPETITIONS):
        algorithm(graph, source, target)
    average_ms = (perf_counter() - start) * 1000 / REPETITIONS
    return path, cost, average_ms


def show_results(results):
    for name, path, cost, average_ms in results:
        print(f"\n[{name}]")
        if not path:
            print("  Güzergâh : yok (hedef kaynaktan ulaşılamıyor)")
            print("  Maliyet  : sonsuz")
        else:
            print(f"  Güzergâh : {' -> '.join(path)}")
            print(f"  Maliyet  : {cost:g} ms")
        print(f"  Süre     : {average_ms:.6f} ms (ortalama, {REPETITIONS} çalıştırma)")

    (_, path_d, cost_d, _), (_, path_b, cost_b, _) = results
    print()
    if cost_d == cost_b:
        print("Sonuç: iki algoritmanın toplam maliyeti aynı.")
        if path_d != path_b:
            print("Not: eşit maliyetli birden fazla yol var; algoritmalar farklı yol seçti.")
    else:
        print("UYARI: algoritmaların maliyetleri farklı çıktı, bir hata olabilir!")
    time_d, time_b = results[0][3], results[1][3]
    if time_d > 0:
        print(f"Bellman-Ford / Dijkstra süre oranı: {time_b / time_d:.2f}x")


def find_route(graph):
    nodes = get_nodes(graph)
    print(f"\nDüğümler: {', '.join(nodes)}")
    source = ask_node(graph, "Kaynak yönlendirici: ")
    target = ask_node(graph, "Hedef yönlendirici : ")

    results = []
    try:
        check_node_exists(graph, source)
        check_node_exists(graph, target)
        for name, algorithm in ALGORITHMS:
            path, cost, average_ms = run_algorithm(algorithm, graph, source, target)
            results.append((name, path, cost, average_ms))
    except ValueError as error:
        print(f"Hata: {error}")
        return

    print(f"\n=== {source} -> {target} ===")
    show_results(results)

    best_path, best_cost = results[0][1], results[0][2]
    if not best_path:
        return
    if can_show():
        if ask_yes_no("\nAğı ve bulunan yolu çizmek ister misiniz?"):
            draw_network(graph, best_path, best_cost, save_path=OUTPUT_IMAGE, show=True)
            print(f"Grafik '{OUTPUT_IMAGE}' dosyasına da kaydedildi.")
    else:
        draw_network(graph, best_path, best_cost, save_path=OUTPUT_IMAGE, show=False)
        print(f"\nEkran bulunamadı; grafik '{OUTPUT_IMAGE}' dosyasına kaydedildi.")


def draw_only(graph):
    if can_show():
        draw_network(graph, save_path=OUTPUT_IMAGE, show=True)
    else:
        draw_network(graph, save_path=OUTPUT_IMAGE, show=False)
    print(f"Grafik '{OUTPUT_IMAGE}' dosyasına kaydedildi.")


def choose_network(current_name, current):
    print("\nAğ seçin:")
    for key, (name, _) in NETWORKS.items():
        print(f"  {key}) {name}")
    choice = ask_int("Seçiminiz: ", 1, len(NETWORKS))
    name, factory = NETWORKS[str(choice)]
    if factory is not None:
        return name, factory()
    n = ask_int("Düğüm sayısı (2-30): ", 2, 30)
    return f"Rastgele ağ ({n} düğüm)", generate_random_graph(n, seed=1)


def print_menu(network_name):
    print(f"\n----- En Kısa Yol (Aktif ağ: {network_name}) -----")
    print("1) Düğümleri listele")
    print("2) En kısa yolu bul (Dijkstra ve Bellman-Ford)")
    print("3) Ağı çiz")
    print("4) Ağı değiştir")
    print("0) Çıkış")


def main():
    network_name, graph = NETWORKS["1"][0], create_sample_network()
    print("Bilgisayar Ağlarında En Kısa Yol Algoritmaları")
    while True:
        print_menu(network_name)
        choice = ask("Seçiminiz: ")
        if choice == "1":
            list_nodes(graph)
        elif choice == "2":
            find_route(graph)
        elif choice == "3":
            draw_only(graph)
        elif choice == "4":
            network_name, graph = choose_network(network_name, graph)
            print(f"Aktif ağ: {network_name}")
        elif choice == "0":
            print("Çıkılıyor.")
            break
        else:
            print(f"Hata: '{choice}' geçerli bir seçenek değil. 0-4 arası bir sayı girin.")


if __name__ == "__main__":
    main()
