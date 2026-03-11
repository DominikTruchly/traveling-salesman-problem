# TSP Solver — Large Neighborhood Search

A Python implementation of a **Travelling Salesman Problem (TSP)** solver using a **Large Neighborhood Search (LNS)** metaheuristic. Built as a university project for the IV126 course.

The solver consistently finds near-optimal solutions across instances ranging from 22 to 666 cities, all within instance-specific time limits. For a detailed description of the implementation, experiments, and results see [Report.pdf](Report.pdf).

![TSP 52 — LNS solution vs optimal tour](assets/tsp52.png)

---

## Algorithm

The solver combines a construction heuristic with an iterative improvement loop:

1. **Construction** — An initial tour is built using a greedy nearest-neighbor heuristic (or its randomized variant).
2. **Perturbation (k-swap)** — A random *k*-swap disrupts the current solution to escape local optima.
3. **Improvement (2-opt)** — A full 2-opt local search is then applied to the perturbed solution.
4. **Acceptance** — The new solution replaces the current one only if it improves the best-known cost.

Steps 2–4 repeat until the instance timeout is reached.

---

## Project Structure

```
solver_template/
    main.py         # Solver entry point + all algorithm implementations
    statistics.py   # Benchmarking script — runs multiple configurations and records results
    test.py         # Unit tests (unittest)
data/
    *.json          # TSP instances (22–666 cities) with distance matrices and optimal solutions
tsp-viz/
    main.py         # Visualization tool for comparing solver output with the optimal tour
    requirements.txt
```

---

## Usage

### Run the solver

```bash
python3 solver_template/main.py <path-to-instance> <path-to-output-solution>
```

**Example:**
```bash
python3 solver_template/main.py data/tsp_52.json solution.json
```

The solver reads the instance JSON, runs LNS until the instance's timeout expires, and writes the best tour found to the output file.

### Run tests

```bash
cd solver_template
python3 -m unittest test.py
```

### Benchmark different configurations

```bash
cd solver_template
python3 statistics.py <path-to-instance>
```

Runs LNS across all combinations of initial solution strategies (`greedy`, `randomized nearest-neighbor`, `random`) and *k* values (`2, 3, 4, 5, 10`), 10 runs each, and saves results to `run_data.json`.

### Visualize a solution

```bash
cd tsp-viz
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt

# Compare your solution with the known optimum
python3 main.py MULTI_SOLUTION <path-to-instance> <path-to-solution>

# Show only the known optimal tour
python3 main.py INSTANCE_BEST <path-to-instance>
```

---

## Instance Format

Each JSON instance contains:
- `Coordinates` — city (x, y) coordinates
- `Matrix` — precomputed symmetric Euclidean distance matrix
- `GlobalBest` / `GlobalBestVal` — known optimal tour and its cost (for reference)
- `Timeout` — time limit in seconds

Instances range from **22 to 666 cities**.

---

## Dependencies

The solver (`solver_template/`) uses **only the Python 3 standard library** — no `pip install` required.

The visualization tool (`tsp-viz/`) requires additional packages listed in `tsp-viz/requirements.txt`.
