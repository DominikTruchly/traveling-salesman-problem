import json
from typing import List, Dict, Any
import sys
from main import read_instance_json, calculate_tour_length, large_neighborhood_search, random_initial_solution, randomized_nearest_neighbor, greedy_initial_solution

def write_run_data(run_data: List[Dict[str, Any]], file_path: str) -> None:
    """Writes the run data to a JSON file
    
    Parameters
    ----------
    run_data : List[Dict[str, Any]]
        List of dictionaries containing the run data
    file_path : str
        Path to the JSON file
    """
    with open(file_path, 'w') as f:
        json.dump(run_data, f)


def run_statistics(instance_path: str):
    """Runs the statistics for the given instance
    
    Parameters
    ----------
    instance_path : str
        Path to the instance file
    """
    
    instance = read_instance_json(instance_path)
    distance_matrix = instance['Matrix']
    timeout = instance["Timeout"]

    initial_solutions = [random_initial_solution, randomized_nearest_neighbor, greedy_initial_solution]
    k_values = [2, 3, 4, 5, 10]
    run_data: List[Dict[str, Any]] = []

    for initial_solution_fn in initial_solutions:
        for k in k_values:
            print("=============================================")
            print(f"Running LNS with initial solution: {initial_solution_fn.__name__} and k = {k}")
            for i in range(10):
                print(f"Run {i+1}")
                initial_solution = initial_solution_fn(distance_matrix)
                solution = large_neighborhood_search(initial_solution, distance_matrix, timeout, k)
                cost = calculate_tour_length(solution, distance_matrix)
                print(f"Final solution cost: {cost}")
                run_data.append({
                    "InitialSolution": initial_solution_fn.__name__,
                    "k": k,
                    "Run": i+1,
                    "Solution": solution,
                    "Cost": cost
                })

    write_run_data(run_data, "run_data.json")
    print("Run data has been saved to run_data.json")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python statistics.py <instance_path>")
        sys.exit(1)

    instance_path = sys.argv[1]
    run_statistics(instance_path)
