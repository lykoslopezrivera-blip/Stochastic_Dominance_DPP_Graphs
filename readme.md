# Stochastic Dominance in Discrete Parking Processes on Graphs

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)


Code accompanying the paper **"Random Sequential Adsorption versus the Uniform Ensemble of Jammed Configurations: Stochastic Dominance on Graphs"** by Robinson Higuita-Diaz, Lykos López and Alejandro Roldán-Correa.

The repository contains the exact computations used in the paper to compare the *sequential* and *static* models of the discrete parking process (unfriendly seating problem) on arbitrary finite simple graphs: enumeration of all graphs up to a given size, exact distributions of the number of occupied vertices, stochastic dominance checks, counterexample search, and the numerical evidence behind the proof of the main theorem in the paper and the conjecture on graphs of maximum degree at most 3.
## Authors

- Robinson Higuita-Diaz
- Lykos López
- Alejandro Roldán-Correa


## Repository structure
```text
Stochastic_Dominance_DPP_Graphs/
├── GeneralArrangement (Section 4-6)/
│   ├── Notebooks/
│   │   └── Verifications.ipynb   # Single-graph analysis & visualization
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
├── LinearArrangement (Section 3)/
│   ├── Estimates_Section_3-4.ipynb
│   └── LikelihoodMonotonicity.ipynb
├── requirements.txt
├── .gitignore
└── README.md
```


### Requirements

- Python 3.12
- Jupyter Notebook or JupyterLab
- Python packages listed in `requirements.txt` (NumPy, Matplotlib, NetworkX)
- **nauty** (only for `GeneralSearch.py`), which provides the `geng` executable

