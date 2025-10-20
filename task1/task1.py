from edmonds_karp import edmonds_karp


# 0: Термінал 1
# 1: Термінал 2
# 2: Склад 1
# 3: Склад 2
# 4: Склад 3
# 5: Склад 4
# 6: Магазин 1
# 7: Магазин 2
# 8: Магазин 3
# 9: Магазин 4
# 10: Магазин 5
# 11: Магазин 6
# 12: Магазин 7
# 13: Магазин 8
# 14: Магазин 9
# 15: Магазин 10
# 16: Магазин 11
# 17: Магазин 12
# 18: Магазин 13
# 19: Магазин 14
def build_capacity_matrix():
    edges = [
        (0, 2, 25), (0, 3, 20), (0, 4, 15),
        (1, 4, 15), (1, 5, 30), (1, 3, 10),
        (2, 6, 15), (2, 7, 10), (2, 8, 20),
        (3, 9, 15), (3, 10, 10), (3, 11, 25),
        (4, 12, 20), (4, 13, 15), (4, 14, 10),
        (5, 15, 20), (5, 16, 10), (5, 17, 15), (5, 18, 5), (5, 19, 10)
    ]

    num_nodes = 20

    result = [[0] * num_nodes for _ in range(num_nodes)]

    for src, dst, capacity in edges:
        result[src][dst] = capacity

    return result


def get_terminal_store_pairs() -> list[tuple[int, int]]:
    return [(t, s) for t in [0, 1] for s in range(6, 20)]


def main():
    capacity_matrix = build_capacity_matrix()

    terminal_store_pairs = get_terminal_store_pairs()

    results = []

    for terminal, store in terminal_store_pairs:
        flow = edmonds_karp(capacity_matrix, terminal, store)
        results.append((terminal, store, flow))

    terminal_names = {0: 'Термінал 1', 1: 'Термінал 2'}
    store_names = {
        6: 'Магазин 1', 7: 'Магазин 2', 8: 'Магазин 3', 9: 'Магазин 4',
        10: 'Магазин 5', 11: 'Магазин 6', 12: 'Магазин 7', 13: 'Магазин 8',
        14: 'Магазин 9', 15: 'Магазин 10', 16: 'Магазин 11', 17: 'Магазин 12',
        18: 'Магазин 13', 19: 'Магазин 14'
    }

    print('Термінал\tМагазин\tФактичний Потік (одиниць)')
    for terminal, store, flow in results:
        print(f'{terminal_names[terminal]}\t{store_names[store]}\t{flow}')


if __name__ == "__main__":
    main()
