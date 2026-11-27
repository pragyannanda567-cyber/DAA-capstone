# CourierOpt — DAA Capstone (100 marks)

## Execution
Requires Python 3.10+. Open a terminal in this folder.

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```
Open the local URL printed by Streamlit. Select dataset size and vehicle capacity in the sidebar. The standard-library CLI also works without installing dependencies: `python demo.py 12 25`. Run tests with `python -m unittest -v`.

## Phase 1 — Design (20 marks)
A courier depot serves six customers on an undirected weighted road graph. Each parcel has an ID, integer weight in kg, priority (1–5), deadline in hours, value and destination. Synthetic value = 10 × priority + 49 − deadline. Road weights are positive distances in km. The objective is to maximize total parcel value subject to capacity, then find an approximate round trip visiting selected destinations. Deadlines influence value and sorting but are not hard time-window constraints.

Pipeline: CSV → merge sort → 0/1 knapsack → Dijkstra shortest paths → nearest-neighbor route → results and benchmark.

## Phase 2 — Prioritization and packing (20 marks)
Merge sort orders by descending priority, ascending deadline and ID. It guarantees O(n log n) time and uses O(n) auxiliary space. Quick sort and bubble sort provide comparison baselines. Quick sort has quadratic worst-case time; bubble sort has quadratic average/worst-case time.

DP[i][w] = DP[i-1][w] when parcel i cannot fit; otherwise max(DP[i-1][w], value[i]+DP[i-1][w-weight[i]]). Base row and column are zero. Backtrack through the table to identify parcels. Time and space O(nW), where W is integer capacity. Sorting does not force selection; DP maximizes the defined value. The packing tab displays the complete table.

## Phase 3 — Route planning (20 marks)
The graph is an adjacency dictionary. Dijkstra uses a min-heap and relaxes edges to compute distances and predecessor links. Time O((V+E) log V) for this simple graph. Compute shortest paths from each selected destination and depot, then repeatedly choose the nearest unvisited destination, finally returning to depot. Nearest-neighbor selection takes O(k²), plus O((k+1)(V+E) log V) preprocessing. The road walk expands each leg into real graph edges. Passing through a customer does not necessarily mean a scheduled delivery there. Nearest neighbor is a heuristic, not a guarantee of globally optimal TSP distance.

## Phase 4 — Testing (20 marks)
Three deterministic datasets: 12, 100 and 500 parcels; same road graph and 25 kg capacity. Each benchmark is the median of five executions using perf_counter; units are milliseconds. See evidence/runtime.csv and evidence/runtime.png. Graph size is fixed, so route timings do not measure graph scaling. Route timing includes its Dijkstra preprocessing. Tests compare sorting with Python sorted, knapsack with exhaustive subset search, and verify route edges, distance, depot return and empty cases. See evidence/tests.txt. Future improvements: 1D DP with reconstruction, cached shortest paths, 2-opt route refinement, and larger graph benchmarks.

## Phase 5 — Demonstration (20 marks)
Default sample: 7 parcels, 24/25 kg, value 469, 34 km round trip. See evidence/sample_output.txt for the full execution trace. The dashboard has prioritization, packing, route and performance tabs. Capture actual dashboard screenshots after running locally if your instructor requires GUI screenshots; supplied evidence is real CLI output and measured runtime chart. The GUI has not been browser-tested in the generation environment.

## Files
- algorithms.py: algorithm implementations
- demo.py: data loading, integration, benchmark and CLI
- app.py: Streamlit dashboard
- test_algorithms.py: correctness tests
- data/: synthetic parcel datasets and roads
- evidence/: execution traces, test results and measured runtime chart/table

## Submission
Upload the ZIP or extract and upload the folder contents to your own GitHub repository. No repository has been published automatically.
