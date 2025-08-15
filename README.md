# Gate Assignment Optimization Project

## Overview
This project optimizes the assignment of flights to airport gates using Mixed Integer Linear Programming (MILP) with the PuLP library. The goal is to minimize the total taxiing cost while respecting gate compatibility and scheduling constraints.

## Workflow
1. **Dataset Download**
   - The flights dataset is downloaded from Kaggle using `kagglehub`.
   - The relevant CSV file (`Flight_Schedule.csv`) is used for optimization.

2. **Data Preparation**
   - `create_data.py` generates a `gates.csv` file based on unique airlines in the flights dataset.
   - Each gate is compatible with specific airlines, and generic gates are also created.

3. **Optimization**
   - `gate_optimizer.py` loads both `Flight_Schedule.csv` and `gates.csv`.
   - The model assigns flights to gates, ensuring:
     - Each flight is assigned to exactly one gate.
     - No two flights overlap at the same gate.
     - Flights are only assigned to compatible gates (by airline).
   - The objective is to minimize the total taxiing cost.

## Files
- `create_data.py`: Generates `gates.csv` from the flights dataset, using airline for compatibility.
- `gate_optimizer.py`: Runs the MILP optimization and prints the optimal gate assignments.
- `gates.csv`: Gate information, including compatible airlines and taxi costs.
- `Flight_Schedule.csv`: Kaggle flights dataset (must be placed in the project directory).

## How to Run
1. **Install dependencies**:
   ```bash
   pip install pandas pulp kagglehub
   ```
2. **Download the flights dataset** (if not already present):
   - Use `kagglehub` in your script, or manually place `Flight_Schedule.csv` in the project directory.
3. **Generate gates.csv**:
   ```bash
   python create_data.py
   ```
4. **Run the optimizer**:
   ```bash
   python gate_optimizer.py
   ```

## Notes
- For large datasets, consider testing with a smaller subset (e.g., first 50 flights) for faster results.
- The optimizer uses airline for gate compatibility due to the dataset structure.
- You can customize the number of gates per airline and generic gates in `create_data.py`.

## Example Output
```
Status: Optimal
Optimal Total Taxi Cost = 7000.0
--- Optimal Gate Assignments ---
Flight 425_0 assigned to Gate GoAir_G1
Flight 423_1 assigned to Gate GoAir_G1
... (more assignments)
```

## License
This project is for educational and research purposes.
