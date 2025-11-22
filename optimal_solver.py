from ortools.sat.python import cp_model


class OptimalGAP:
    def __init__(self, problem, time_limit=60, workers=8):
        self.m = problem["m"]
        self.n = problem["n"]
        self.profit = problem["profit"]
        self.resource = problem["resource"]
        self.capacity = problem["capacity"]
        self.time_limit = time_limit
        self.workers = workers

    def solve(self):
        model = cp_model.CpModel()

        x = {
            (i, j): model.NewBoolVar(f"x_{i}_{j}")
            for i in range(self.m) for j in range(self.n)
        }

        # Кожна задача призначається рівно одному агенту
        for j in range(self.n):
            model.Add(sum(x[(i, j)] for i in range(self.m)) == 1)

        # Обмеження по ресурсах
        for i in range(self.m):
            model.Add(
                sum(self.resource[i][j] * x[(i, j)] for j in range(self.n))
                <= self.capacity[i]
            )

        # Максимізація прибутку
        model.Maximize(
            sum(self.profit[i][j] * x[(i, j)] for i in range(self.m) for j in range(self.n))
        )

        solver = cp_model.CpSolver()
        solver.parameters.num_search_workers = self.workers
        solver.parameters.max_time_in_seconds = float(self.time_limit)

        status = solver.Solve(model)

        if status not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
            return None, None

        # Формуємо рішення
        assignment = [-1] * self.n
        total_profit = 0

        for j in range(self.n):
            for i in range(self.m):
                if solver.Value(x[(i, j)]):
                    assignment[j] = i
                    total_profit += self.profit[i][j]
                    break

        return assignment, total_profit
