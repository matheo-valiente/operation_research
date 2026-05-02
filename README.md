# Operations Research Project — Group 3, Team 7

Mathéo Valiente, Alban Pascal, Augustin Polette.

## Requirements
pip install matplotlib

(Python 3.10+ ; only `matplotlib` is needed, the rest is the standard library.)

## How to run

**Solve any of the 12 problems interactively:**
python3 main.py

Generate the 24 execution traces** (`traces/3-7-traceX-{nw,bh}.txt`) :
python3 generate_traces.py

**Generate the 7 complexity plots** in `plots/` :
python3 complexity_study.py

## Files

- `main.py` — interactive solver
- `algorithms.py` — North-West, Balas-Hammer, total cost
- `stepping_stone.py` — stepping-stone method with potentials, BFS for cycle/connectivity
- `utils.py` — file reader and table displays
- `generate_traces.py` — produces the 24 trace files
- `complexity_study.py` — worst-case complexity study
- `data/` — the 12 input problems
- `traces/` — generated execution traces
- `plots/` — generated complexity plots
