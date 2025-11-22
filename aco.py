import random

class ACO:
    # Найбільш оптимально
    #def __init__(self, problem, ants=100, alpha=0.2, beta=0.8, rho=0.5, iterations=300, Q=1.0): 
    def __init__(self, problem, ants=100, alpha=1.0, beta=2.0, rho=0.5, iterations=100, Q=1.0):
        # Дані
        self.assignments_history = []
        self.profits_history = []
        self.m = problem["m"]
        self.n = problem["n"]
        self.profit = problem["profit"]
        self.resource = problem["resource"]
        self.capacity = problem["capacity"]

        # Параметри алгоритму
        self.ants = ants
        self.alpha = alpha
        self.beta = beta
        self.rho = rho
        self.iterations = iterations
        self.Q = Q

        # Початкові феромони (невеликі додатні значення)
        self.pheromone = [[1.0 for _ in range(self.n)] for _ in range(self.m)]

        # Найкраще рішення
        self.best_profit = -1
        self.best_assignment = None

    # Обчислення евристики η[i][j] = profit/resource
    def heuristic(self, i, j):
        r = self.resource[i][j]
        return self.profit[i][j] / r if r > 0 else 0.0001

    # Перевірка, чи можна призначити j → i без порушення capacity
    def feasible(self, used_resource, i, j):
        return used_resource[i] + self.resource[i][j] <= self.capacity[i]

    # Побудова рішення однією мурахою
    def construct_solution(self):
        assignment = [-1] * self.n
        used_resource = [0] * self.m
        total_profit = 0

        for j in range(self.n):
            # Список допустимих агентів
            feasible_agents = [
                i for i in range(self.m)
                if self.feasible(used_resource, i, j)
            ]

            # Якщо немає жодного допустимого агента → недопустиме рішення
            if not feasible_agents:
                return None, -1

            # Обчислення ваг (τ^α * η^β)
            weights = []
            for i in feasible_agents:
                tau = self.pheromone[i][j] ** self.alpha
                eta = self.heuristic(i, j) ** self.beta
                weights.append(tau * eta)

            # Вибір агента за ймовірністю
            total = sum(weights)
            r = random.random() * total

            cumulative = 0.0
            for idx, w in enumerate(weights):
                cumulative += w
                if cumulative >= r:
                    chosen = feasible_agents[idx]
                    break

            assignment[j] = chosen
            used_resource[chosen] += self.resource[chosen][j]
            total_profit += self.profit[chosen][j]

        return assignment, total_profit

    # Оновлення феромонів
    def update_pheromones(self, assignment, total_profit):
        # Випаровування
        for i in range(self.m):
            for j in range(self.n):
                self.pheromone[i][j] *= (1 - self.rho)

        # Додавання феромонів за найкращу мураху
        for j in range(self.n):
            i = assignment[j]
            self.pheromone[i][j] += self.Q * (self.profit[i][j] / total_profit)

    # Основна функція запуску ACO
    def solve(self):
        for it in range(self.iterations):
            iter_best_profit = -1
            iter_best_assignment = None

            # Створюємо мурах
            for _ in range(self.ants):
                assignment, total_profit = self.construct_solution()

                if assignment is None:
                    continue  # недопустиме рішення

                if total_profit > iter_best_profit:
                    iter_best_profit = total_profit
                    iter_best_assignment = assignment

            # Якщо в цій ітерації не було жодного допустимого рішення
            if iter_best_profit < 0:
                continue

            self.assignments_history.append(iter_best_assignment.copy())
            self.profits_history.append(iter_best_profit)

            # Оновлення глобального найкращого
            if iter_best_profit > self.best_profit:
                self.best_profit = iter_best_profit
                self.best_assignment = iter_best_assignment

            # Оновлення феромонів за найкращою мурахою в ітерації
            self.update_pheromones(iter_best_assignment, iter_best_profit)

            print(f"Iteration {it+1}/{self.iterations}, best profit = {iter_best_profit}")

        return self.best_assignment, self.best_profit
