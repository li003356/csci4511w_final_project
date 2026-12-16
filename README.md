# CSCI 4511W Final Project

Project GitHub link:
https://github.com/li003356/csci4511w_final_project

## Comparing A* and Dijkstra's Algorithms for Road Navigation with Turn Penalties

**Authors:** Yingtao Li and Yonaf Erenna  
**Course:** CSCI 4511W — Introduction to Artificial Intelligence  
**Semester:** Fall 2026  
**Institution:** University of Minnesota Twin Cities

## Project Overview

This project investigates the performance of A* and Dijkstra's algorithms for road navigation using real-world road networks in Minneapolis. The experiments evaluate the effects of different heuristic functions, road network layouts, and left-turn penalties on search efficiency and route quality.

## Environment and Installation

The project is developed using Python 3.12.8.

Verify your Python version:

`python3 --version`

Install the required Python libraries from the project root directory:

`python3 -m pip install -r requirements.txt`

Verify that all required libraries are installed:

`python3 -c "import osmnx, networkx, numpy, pandas, matplotlib, pytest; print('All dependencies installed successfully')"`

The exact dependency versions are specified in `requirements.txt`.

## Project Structure

| Directory | Description |
|---|---|
| `src/` | Project implementation |
| `data/` | Road network datasets |
| `tests/` | Correctness and unit tests |
| `results/` | Experimental results |
| `results/figures/` | Experimental visualizations |
| `report/` | LaTeX final report |
| `aima-python/` | Local course reference repository (not tracked) |

## Reference Code

The `aima-python/` repository provided in CSCI 4511W is used as a reference for search algorithms. All original project implementations should be developed in `src/` without modifying the original AIMA source code.

Since `aima-python/` is an independent Git repository, it is excluded from our shared GitHub repository through `.gitignore` to avoid tracking a nested Git repository.

### Setting Up the Local AIMA Repository

**To Yonaf:**

You can choose either of the following options:

**Option 1 — Use your existing course repository (recommended)**

Copy your entire `aima-python/` repository from your previous problem set directory into the root directory of our final project. This ensures that we reference the version used throughout the course.

You may remove your previous problem set implementation files from the copied repository, as they are not required for the final project.

**Option 2 — Clone a new repository**

From the root directory of our final project, run:

`git clone --recurse-submodules https://github.com/aimacode/aima-python.git`

The `aima-python/` directory will be automatically created. Only use this option if the directory does not already exist.

Note that the latest version of the AIMA repository may differ from the version previously used in class.

The AIMA repository is maintained locally by each contributor and will not be tracked or synchronized through our shared GitHub repository. Installing additional AIMA dependencies is not required because the repository is used solely as reference code.

## Team Responsibilities

**Yingtao Li**
- A* search implementation
- Heuristic functions
- Algorithm testing and evaluation

**Yonaf Erenna**
- Dijkstra's algorithm implementation
- Road network data preparation
- Algorithm testing and evaluation

**Shared Responsibilities**
- Turn-aware routing
- Experimental design
- Performance evaluation
- Results analysis
- Final report

## Collaboration Workflow

- `main` contains integrated and tested code.
- Each contributor works on a separate development branch.
- Changes should be committed and pushed regularly.
- Completed components should be reviewed through pull requests before merging into `main`.

## Project Status

Under development.