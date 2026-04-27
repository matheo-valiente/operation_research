## 📌 Project Overview

The goal is to find the optimal distribution of goods from $n$ suppliers with specific provisions ($P_i$) to $m$ customers with specific orders ($C_j$) such that the total cost of transport is minimized. This program handles the **balanced case**, where total supply equals total demand.

### Core Algorithms
* **Initial Proposal Methods**: 
    * **North-West Corner Rule**: A simple, fast method for an initial basic feasible solution.
    * **Balas-Hammer (Vogel's Approximation Method)**: A more advanced heuristic that calculates penalties for rows and columns to find a better starting point.
* **Optimization**: 
    * **Stepping-Stone Method with Potentials**: An iterative algorithm that moves from an initial solution toward the global optimum.
* **Graph Theory Logic**:
    * **Acyclicity Test**: Uses a **Breadth-First Search (BFS)** algorithm to detect cycles.
    * **Connectivity Test**: Uses **BFS** to ensure the transport graph is connected and to handle degenerate cases by adding $\epsilon$ edges.

---

## 📂 Project Structure

```text
.
├── algorithms.py       # Implementation of NW, Balas-Hammer, and cost calculations
├── stepping_stone.py   # Core logic for the Stepping-Stone method and graph tests
├── utils.py            # Data reading (.txt) and matrix display functions
├── main.py             # Interactive CLI for testing specific problems
├── generate_traces.py  # Script to generate required execution logs
├── complexity_study.py # Performance analysis and plotting
├── data/               # Folder containing the 12 problem .txt files
├── traces/             # Folder for generated execution traces
└── plots/              # Folder for complexity scatter plots and envelopes
```

---

## ⚙️ Getting Started

### Prerequisites
* **Python 3.11+**
* **Matplotlib**: For generating complexity study plots.

```bash
pip install matplotlib
```

### Input Data Format
Problem files are stored in `.txt` format following a specific structure:
1. Number of suppliers $n$ and customers $m$.
2. Iterative list of unit costs $a_{i,j}$ followed by the supplier's provision $P_i$.
3. Final list of customer orders $C_j$.

---

## 🚀 Usage

### 1. Interactive Solver
Run the main script to solve any of the 12 appendix problems interactively.
```bash
python main.py
```
You will be prompted to choose a problem number and an initialization algorithm (NW or BH).

### 2. Generating Official Traces
To generate the required execution traces for the 12 appendix problems (in both NW and BH cases), use the generation script.
```bash
python generate_traces.py
```
*Files are named following the official convention: `Group-Team-Problem-Algo.txt`.*

### 3. Complexity Analysis
The program includes a robust study of **worst-case complexity**. It generates random $n \times n$ problems and measures CPU execution time for 100 iterations per $n$ value.
```bash
python complexity_study.py
```
The script outputs scatter plots and an **upper envelope** to identify the complexity class (e.g., $O(n^2)$).

---

## 📊 Complexity Classes Evaluated
The project identifies the growth rate of algorithms according to the following classes:
* **Logarithmic**: $O(\log n)$
* **Linear**: $O(n)$
* **Quasi-linear**: $O(n \log n)$
* **Quadratic**: $O(n^2)$
* **Polynomial**: $O(n^k)$
* **Exponential**: $O(k^n)$

---

## 📬 Submission and Presentation
* **Deadline**: Saturday, May 2.
* **Deliverables**: Code, 12 traces, 12 input files, and a 4-page complexity report.
* **Oral Defense**: A 10-minute presentation using **pseudo-code only** (no raw code permitted on slides).

---
*Operations Research Teaching Team - Efrei Paris*
