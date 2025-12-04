# Bidirectional Dijkstra's Algorithm – Python Implementation

This project implements an advanced version of **Bidirectional Dijkstra’s Algorithm** for finding the shortest path between two nodes in a weighted, directed graph. It is developed for an academic assignment focusing on reducing search complexity by running Dijkstra from **both the source and target nodes simultaneously**.

---

## Features

* * Weighted & directed graph using adjacency lists
* * Standard Dijkstra’s algorithm (baseline)
* * Bidirectional Dijkstra’s algorithm (optimized)
* * Two priority queues (forward & backward)
* * Meeting-point detection and shortest path merging
* * Complete path reconstruction
* * Benchmark comparison between Uni-Dijkstra and Bi-Dijkstra
* * Example trace for your report

---

## Project Structure

```
Bidirectional-Dijkstra-Project/
│
├── src/
│   ├── graph.py
│   ├── dijkstra.py
│   ├── bidirectional_dijkstra.py
│   ├── example_trace.py
│   ├── benchmark.py
│
├── tests/
│   ├── test_small_graph.py
│   ├── test_large_graph.py
│
├── report/
│   └── Project_Report_Bidirectional_Dijkstra.pdf
│
└── README.md
```

---

## How to Run

### **1. Clone the Repository**

```bash
git clone https://github.com/<your-username>/Bidirectional-Dijkstra-Project.git
cd Bidirectional-Dijkstra-Project/src
```

---

### **2. Run Example Trace**

Tests the algorithm on a small graph:

```bash
python example_trace.py
```

Expected output:

```
Shortest distance: 3
Path: ['A', 'B', 'C', 'D']
```

---

### **3. Run Benchmark**

Compares Standard vs Bidirectional Dijkstra:

```bash
python benchmark.py
```

---

##  Algorithms Implemented

### - Standard Dijkstra’s Algorithm

Used for baseline benchmarking and correct path validation.

### - Bidirectional Dijkstra’s Algorithm

* Search from **source → target** and **target → source**
* Searches meet in the middle
* Faster for large, sparse graphs
* Reduces visited nodes dramatically

---

## Performance Benefits

Bidirectional Dijkstra significantly improves:

* * Execution speed
* * Number of visited nodes
* * Priority queue operations

Especially for long-distance queries in large graphs.

---

## Report

A complete academic report is available in:

```
report/Project_Report_Bidirectional_Dijkstra.pdf
```

Includes:

* Introduction
* Graph design
* Algorithm details
* Complexity analysis
* Step-by-step trace
* Benchmark results
* Screenshots / diagrams

---

## Requirements

```
Python 3.8+
```

(Optional packages if you use visualization)

```
matplotlib
networkx
```

---

## Contributing

Feel free to submit improvements, test cases, or optimizations.

---

## License

For **academic use** only.

---

# Thank You for Viewing This Project!
