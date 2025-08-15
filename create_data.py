
import kagglehub
import pandas as pd
import os

# Download latest version of the dataset
path = kagglehub.dataset_download("nikhilkhetan/indian-flight-schedules")
print("Path to dataset files:", path)

# Auto-detect flights CSV file
flights_csv = None
for file in os.listdir(path):
    if 'flight' in file.lower() and file.endswith('.csv'):
        flights_csv = os.path.join(path, file)
        break

if not flights_csv:
    raise FileNotFoundError("No flights CSV file found in the downloaded dataset.")

flights_df = pd.read_csv(flights_csv)
print("Loaded flights dataset from:", flights_csv, "with shape:", flights_df.shape)



# Extract unique airlines, dropping NaN values
airlines = sorted(flights_df['airline'].dropna().unique())
print("Unique airlines:", airlines)

# Create gates: one for each airline, plus a few generic gates
num_gates_per_airline = 2  # You can change this value
generic_gate_count = 2  # Number of gates compatible with all airlines

gate_data = {
    'gate_id': [],
    'compatible_aircraft': [],  # Now represents compatible airlines
    'taxi_cost': []
}

# Add gates for each airline
for idx, airline in enumerate(airlines):
    for n in range(num_gates_per_airline):
        gate_id = f"{airline}_G{n+1}"
        gate_data['gate_id'].append(gate_id)
        gate_data['compatible_aircraft'].append([airline])
        gate_data['taxi_cost'].append(100 + 20 * idx + 10 * n)  # Example cost formula

# Add generic gates
for n in range(generic_gate_count):
    gate_id = f"GEN_G{n+1}"
    gate_data['gate_id'].append(gate_id)
    gate_data['compatible_aircraft'].append(airlines)
    gate_data['taxi_cost'].append(200 + 10 * n)

gates_df = pd.DataFrame(gate_data)
gates_df.to_csv('gates.csv', index=False)
print("gates.csv created successfully with shape:", gates_df.shape)
