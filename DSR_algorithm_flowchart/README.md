# Flow chart of DSR Algorithm with Optimisation

This directory contains resources, code, and outputs for the DSR (Dynamic Source Routing) algorithm, including flow chart and optimisations at suitable stages.

## Structure

- basic/: Basic implementation and outputs
  - cpp/dsr_basic.cpp: Simple, detailed, and optimised DSR algorithm simulations in C++
  - python/dsr_simulation.py: Simple, detailed, and optimised DSR algorithm simulations in Python
- modified/: Optimised implementation and outputs
  - cpp/modified_dsr.cpp: Fully optimised DSR algorithm simulation in C++
  - python/modified_dsr.py: Fully optimised DSR algorithm simulation in Python

## Instructions

- Refer to `DSR_flowchart.txt` for the flow chart and optimisation details.
- Use the code in `basic/` for simple, detailed, and optimised DSR simulations.
- Use the code in `modified/` for the fully optimised DSR algorithm simulation.
- Compile C++ files with `g++ filename.cpp -o outputname` and run the executable.
- Run Python files with `python filename.py`.

## Modified DSR Implementation

The modified implementation demonstrates optimisations such as:

- Route caching
- Intermediate node reply
- Local repair on link break

See code and flow chart for details.
