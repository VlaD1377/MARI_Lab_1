from reader import read_gap_file
from aco import ACO
from optimal_solver import OptimalGAP
from visualizer import assignment_history_animate

problem = read_gap_file("data/a05100")

print("=== ACO ===")
aco_instance = ACO(problem)
assignment_aco, profit_aco = aco_instance.solve()
print("ACO profit:", profit_aco)

print("\n=== Optimal Solver ===")
opt_solver = OptimalGAP(problem)
assignment_opt, profit_opt = opt_solver.solve()
print("Optimal profit:", profit_opt)

assignment_history_animate(
    aco_instance.assignments_history, 
    aco_instance.profits_history, 
    problem['m'], 
    problem['n']
)