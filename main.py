from data import subjects, conflicts
from greedy_coloring import greedy_coloring
from backtracking_coloring import solve_backtracking
from utils import print_schedule

print("=== Greedy Algorithm Solution ===")
greedy_result = greedy_coloring(subjects, conflicts)
print_schedule(greedy_result)

print("\n=== Backtracking (Optimal) Solution ===")
optimal_result = solve_backtracking(subjects, conflicts)
print_schedule(optimal_result)