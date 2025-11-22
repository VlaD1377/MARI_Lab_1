def read_gap_file(path):
    with open(path, "r") as f:
        data = list(map(int, f.read().split()))

    pos = 0

    m = data[pos]; pos += 1
    n = data[pos]; pos += 1

    # Читаємо m × n значень прибутків
    profit = []
    for _ in range(m):
        row = data[pos:pos + n]
        profit.append(row)
        pos += n

    # m × n витрат
    resource = []
    for _ in range(m):
        row = data[pos:pos + n]
        resource.append(row)
        pos += n

    # m capacity
    capacity = data[pos:pos + m]
    pos += m

    return {
        "m": m,
        "n": n,
        "profit": profit,
        "resource": resource,
        "capacity": capacity
    }


def print_gap_data(problem):
    print(f"Агентів (m): {problem['m']}")
    print(f"Завдань (n): {problem['n']}\n")

    print("Прибутки (по 10 значень для прикладу):")
    for row in problem["profit"]:
        print(" ", row[:10])

    print("\nРесурси (по 10 значень):")
    for row in problem["resource"]:
        print(" ", row[:10])

    print("\nЄмності агентів:")
    print(" ", problem["capacity"])
