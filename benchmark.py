"""Performans karşılaştırması: python benchmark.py [--plot]"""

import argparse
import platform
from time import perf_counter

from graph import generate_random_graph
from dijkstra import dijkstra
from bellman_ford import bellman_ford

SIZES = (10, 50, 100, 500)
SEED = 1


def measure(algorithm, graph, source, target, repetitions):
    """Ortalama çalışma süresini milisaniye cinsinden döndürür."""
    start = perf_counter()
    for _ in range(repetitions):
        algorithm(graph, source, target)
    return (perf_counter() - start) * 1000 / repetitions


def run_benchmark():
    results = []
    for n in SIZES:
        repetitions = 1000 if n < 500 else 200
        graph = generate_random_graph(n, seed=SEED)
        source, target = "R1", f"R{n}"
        # Ölçüm öncesi doğrulama ve ısınma; graf üretimi ölçüme dahil değil.
        path_d, cost_d = dijkstra(graph, source, target)
        path_b, cost_b = bellman_ford(graph, source, target)
        if not path_d or not path_b or cost_d != cost_b:
            raise ValueError(f"{n} düğümlü ağda algoritma sonuçları uyuşmuyor.")
        for _ in range(5):
            dijkstra(graph, source, target)
            bellman_ford(graph, source, target)

        # Beş ölçüm bloğunda sıra değiştirerek sıra etkisini azalt.
        times = {dijkstra: [], bellman_ford: []}
        for i in range(5):
            algorithms = (dijkstra, bellman_ford) if i % 2 == 0 else (bellman_ford, dijkstra)
            for algorithm in algorithms:
                times[algorithm].append(measure(algorithm, graph, source, target, repetitions // 5))
        d_time = sum(times[dijkstra]) / 5
        b_time = sum(times[bellman_ford]) / 5
        results.append({"n": n, "edges": sum(map(len, graph.values())) // 2,
                        "repetitions": repetitions, "cost": cost_d,
                        "dijkstra_ms": d_time, "bellman_ford_ms": b_time})
    return results


def print_results(results):
    print(f"Python {platform.python_version()} | {platform.system()} {platform.machine()} | seed={SEED}")
    print(f"{'Düğüm':>6} {'Kenar':>6} {'Tekrar':>7} {'Maliyet(ms)':>12} "
          f"{'Dijkstra(ms)':>14} {'Bellman-Ford(ms)':>18} {'BF/D':>9}")
    for row in results:
        ratio = row['bellman_ford_ms'] / row['dijkstra_ms']
        print(f"{row['n']:>6} {row['edges']:>6} {row['repetitions']:>7} "
              f"{row['cost']:>12g} {row['dijkstra_ms']:>14.6f} "
              f"{row['bellman_ford_ms']:>18.6f} {ratio:>8.2f}x")


def plot_results(results):
    import matplotlib.pyplot as plt

    sizes = [row['n'] for row in results]
    plt.figure(figsize=(8, 5))
    plt.plot(sizes, [row['dijkstra_ms'] for row in results], 'o-', label='Dijkstra')
    plt.plot(sizes, [row['bellman_ford_ms'] for row in results], 's-', label='Bellman-Ford')
    plt.xlabel('Düğüm sayısı')
    plt.ylabel('Ortalama çalışma süresi (ms)')
    plt.title('En kısa yol algoritmalarının performans karşılaştırması')
    plt.xticks(sizes)
    plt.grid(alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.savefig('benchmark_sonuc.png', dpi=160)
    plt.close()
    print('Grafik kaydedildi: benchmark_sonuc.png')


def main():
    parser = argparse.ArgumentParser(description='Dijkstra ve Bellman-Ford performans testi')
    parser.add_argument('--plot', action='store_true', help='Sonuç grafiğini PNG olarak kaydet')
    args = parser.parse_args()
    results = run_benchmark()
    print_results(results)
    if args.plot:
        plot_results(results)


if __name__ == '__main__':
    main()
