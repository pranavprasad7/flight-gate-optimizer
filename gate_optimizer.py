
import kagglehub
import pandas as pd
from pulp import LpProblem, LpVariable, lpSum, LpMinimize, value


# Download latest version
path = kagglehub.dataset_download("nikhilkhetan/indian-flight-schedules")
print("Path to dataset files:", path)

# --- 1. Load and Preprocess Data ---

flights = pd.read_csv('Flight_Schedule.csv').head(50)
gates = pd.read_csv('gates.csv')

# Convert string representation of list to actual list
gates['compatible_aircraft'] = gates['compatible_aircraft'].apply(eval)


# Create unique flight keys for each row
flight_keys = [f"{row['flightNumber']}_{idx}" for idx, row in flights.iterrows()]
gate_ids = gates['gate_id'].tolist()

taxi_costs = gates.set_index('gate_id')['taxi_cost'].to_dict()
gate_compat = gates.set_index('gate_id')['compatible_aircraft'].to_dict()

# --- 2. Initialize the MILP Model ---
model = LpProblem("Gate_Assignment_Optimization", LpMinimize)

# --- 3. Define Decision Variables ---
# x_ij is 1 if flight i is assigned to gate j, 0 otherwise
assign_vars = LpVariable.dicts("Assign", (flight_keys, gate_ids), 0, 1, 'Binary')

# --- 4. Define the Objective Function ---
# Minimize the total taxiing cost
model += lpSum(taxi_costs[j] * assign_vars[i][j] for i in flight_keys for j in gate_ids), "Total_Taxiing_Cost"

# --- 5. Define the Constraints ---
# Constraint 1: Each flight must be assigned to exactly one gate.
for idx, i in enumerate(flight_keys):
    model += lpSum(assign_vars[i][j] for j in gate_ids) == 1, f"One_Gate_Per_Flight_{i}"


# Constraint 2: A gate can only have one flight at a time (no overlaps).
def time_to_minutes(t):
    if pd.isna(t):
        return None
    parts = str(t).split(':')
    if len(parts) == 2:
        return int(parts[0]) * 60 + int(parts[1])
    return None

for j in gate_ids:
    for i1 in range(len(flight_keys)):
        for i2 in range(i1 + 1, len(flight_keys)):
            f1 = flights.iloc[i1]
            f2 = flights.iloc[i2]
            arr1 = time_to_minutes(f1['scheduledArrivalTime'])
            dep1 = time_to_minutes(f1['scheduledDepartureTime'])
            arr2 = time_to_minutes(f2['scheduledArrivalTime'])
            dep2 = time_to_minutes(f2['scheduledDepartureTime'])
            if None in [arr1, dep1, arr2, dep2]:
                continue  # skip if any time is missing
            # Check for time overlap
            if max(arr1, arr2) < min(dep1, dep2):
                model += assign_vars[flight_keys[i1]][j] + assign_vars[flight_keys[i2]][j] <= 1, f"No_Overlap_at_Gate_{j}_between_{flight_keys[i1]}_and_{flight_keys[i2]}"


# Constraint 3: Airline-gate compatibility.
for i_idx, flight in flights.iterrows():
    flight_key = flight_keys[i_idx]
    for j_idx, gate in gates.iterrows():
        if str(flight['airline']) not in gate['compatible_aircraft']:
            model += assign_vars[flight_key][gate['gate_id']] == 0, f"Compatibility_{flight_key}_{gate['gate_id']}"

# --- 6. Solve the Model ---
model.solve()

# --- 7. Display the Results ---
from pulp import LpStatus
print(f"Status: {LpStatus[model.status]}")
print(f"Optimal Total Taxi Cost = {value(model.objective)}")
print("\n--- Optimal Gate Assignments ---")
for i in flight_keys:
    for j in gate_ids:
        if assign_vars[i][j].varValue == 1:
            print(f"Flight {i} assigned to Gate {j}")