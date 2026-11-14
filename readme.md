# Stochastic Dominance in Discrete Parking Processes on Graphs

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)


Code accompanying the paper **"Random Sequential Adsorption versus the Uniform Ensemble of Jammed Configurations: Stochastic Dominance on Graphs"** by Robinson Higuita-Diaz, Lykos López and Alejandro Roldán-Correa.



## Overview

This repository contains the exact computational verification for all results in the paper comparing two probabilistic models of the discrete parking process (random sequential adsorption with nearest-neighbor exclusion) on finite simple graphs:

- **Sequential model**: Particles adsorb sequentially at uniformly random available sites
- **Static model**: All jammed configurations (maximal independent sets) are equiprobable

The code verifies:
1. **Theorem 1**: Sequential model first-order stochastically dominates static model on all path graphs
2. **Proposition 3**: Dominance extends to all cycle graphs
3. **Proposition 4**: Verification for all 31 connected graphs with |V| < 6
4. **Section 5**: Explicit counterexamples where static dominates sequential (Δ ≥ 4)
5. **Section 6**: Disconnected graphs analysis
6. **Conjecture**: Sequential dominance holds for all graphs with Δ(G) ≤ 3

## Repository Structure

```
Stochastic_Dominance_DPP_Graphs/
├── GeneralArrangement/
│   ├── Notebooks/
│   │   └── StructureAndExamples.ipynb   # Single-graph analysis & visualization
│   └── Source/
│       ├── Calc_PerGraph.py             # Core: exact enumeration & dominance check
│       ├── GeneralSearch.py             # Exhaustive search via nauty/geng
│       └── Graph.py                     # Visualization (auxiliary)
├── Conjecture/
│   ├── Notebooks/
│   │   └── verification.ipynb           # Random Δ≤3 graph verification
│   └── Source/
│       ├── RandomGraph.py               # Random connected graph generator (Δ≤3)
│       └── Verify_General_D_1.py        # Fast DP verification for D₁
├── LinearArrangement/
│   ├── Estimates_EN.ipynb               # Padovan asymptotic estimates verification
│   └── r_n_monotonicity.ipynb           # Exact rₙ(k) monotonicity check (n=1..73)
├── tests/
│   ├── test_calc_pergraph.py            # Property-based tests for core module
│   ├── test_conjecture.py               # Tests for Conjecture module
│   └── test_linear_arrangement.py       # Tests for path graph results
├── requirements.txt                     # Minimal dependencies
├── pyproject.toml                       # Packaging configuration
├── CITATION.cff                         # Citation metadata
├── CONTRIBUTING.md                      # Contribution guidelines
├── LICENSE                              # MIT License
└── README.md
```

## Installation

### Core Dependencies

```bash
pip install -r requirements.txt
```

Required packages:
- Python ≥ 3.10
- numpy ≥ 1.24
- scipy ≥ 1.10
- networkx ≥ 3.0
- matplotlib ≥ 3.7
- mpmath ≥ 1.3

### For Exhaustive Graph Search (GeneralSearch.py)

You need the **nauty/geng** executable for graph generation:

**Linux (Ubuntu/Debian):**
```bash
sudo apt-get install nauty
```

**Linux (Fedora):**
```bash
sudo dnf install nauty
```

**macOS (Homebrew):**
```bash
brew install nauty
```

**Conda (cross-platform):**
```bash
conda install -c conda-forge nauty
```

**Windows:**
Download from http://pallini.di.uniroma1.it/ or use `conda install -c conda-forge nauty`

The `geng` executable must be in your system PATH, or set the `GENG_PATH_OVERRIDE` environment variable:
```bash
export GENG_PATH_OVERRIDE=/path/to/geng
```

## Reproducing Paper Results

### 1. Path Graph Dominance (Theorem 1) — LinearArrangement/

**Exact rational verification of rₙ(k) monotonicity for n=1..73:**

```bash
cd LinearArrangement
jupyter notebook r_n_monotonicity.ipynb
```

Run all cells. The notebook uses exact rational arithmetic (`fractions.Fraction`) to verify strict monotonicity of the likelihood ratio `rₙ(k)` for all 432 consecutive admissible pairs in n=1..72, plus n=73 for the asymptotic threshold.

**Padovan estimates verification:**

```bash
jupyter notebook Estimates_EN.ipynb
```

Verifies all Padovan asymptotic constants (κ, θ, boundary bounds) using mpmath high-precision arithmetic.

### 2. Cycle Graphs and Small Graphs (Propositions 3 & 4) — GeneralArrangement/

```bash
cd GeneralArrangement/Notebooks
jupyter notebook StructureAndExamples.ipynb
```

Run all cells. The notebook:
- Analyzes path graphs, cycles (n=3..6), and trees individually
- Produces exact CDF tables for all 31 connected graphs with |V| < 6
- Verifies D₁ holds for all cases

### 3. Counterexamples (Section 5) — GeneralArrangement/

Run in Python:

```python
from GeneralArrangement.Source.Calc_PerGraph import analyze_graph_dominance

# Section 5.1: Family of counterexamples (two cliques + center)
# n=2, m=3: 6 vertices, static dominates
matrix = [
    [0,1,1,1,1,0],
    [1,0,1,0,0,0],
    [1,1,0,0,0,0],
    [1,0,0,0,1,0],
    [1,0,0,1,0,1],
    [1,0,0,0,1,0],
]
analyze_graph_dominance(matrix)

# Section 5.2: Δ=4 counterexample (6 vertices)
# Section 5.3: 8-vertex incomparability example
```

### 4. Disconnected Graphs (Section 6) — GeneralArrangement/

```python
from GeneralArrangement.Source.Calc_PerGraph import analyze_graph_dominance

# Example 1: D₁ ⊕ D₂ → D₂
# Example 2: D₁ ⊕ D₂ → D₁
# Example 3: D₁ ⊕ D₂ → crossing
```

### 5. Conjecture Verification (Δ ≤ 3) — Conjecture/

```bash
cd Conjecture/Notebooks
jupyter notebook verification.ipynb
```

Generates random connected graphs with Δ ≤ 3 and verifies D₁ using fast DP-based algorithm.

### 6. Exhaustive Search (Observation 1) — GeneralArrangement/

Requires nauty/geng installed:

```python
from GeneralArrangement.Source.GeneralSearch import report_first_dominance_failure

# All graphs up to 7 vertices
report_first_dominance_failure(6, mode=0)  # D₁ failure
report_first_dominance_failure(7, mode=0)
report_first_dominance_failure(8, mode=2)  # Crossing
```

## Citation

If you use this code, please cite:

```bibtex
@software{higuita2026stochastic,
  title = {Stochastic Dominance in Discrete Parking Processes on Graphs},
  author = {Higuita-Diaz, Robinson and López, Lykos and Roldán-Correa, Alejandro},
  year = {2026},
  url = {https://github.com/lykoslopezrivera-blip/Stochastic_Dominance_DPP_Graphs},
}
```

```bibtex
@article{higuita2026rsa,
  title = {Random Sequential Adsorption versus the Uniform Ensemble of Jammed Configurations: Stochastic Dominance on Graphs},
  author = {Higuita-Diaz, Robinson and López, Lykos and Roldán-Correa, Alejandro},
  journal = {Journal of Statistical Physics},
  year = {2026},
}
```

## License

MIT License - see [LICENSE](LICENSE) for details.

## Authors

- **Robinson Higuita-Diaz** (Escuela de Matemáticas y Estadística, UPTC, Colombia)
- **Lykos López** (Instituto de Matemáticas, Universidad de Antioquia, Colombia)
- **Alejandro Roldán-Correa** (Instituto de Matemáticas, Universidad de Antioquia, Colombia)

