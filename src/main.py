from pathlib import Path
import numpy as np

if __name__ == "__main__":
    # 1. DEFINE OUR DISCRETE MATH SETS (The dimensions of our Cartesian Product)
    locations = np.array(['BHMBCCPST01', 'BHMBCCTHL01', 'BHMNCPNHS01'])
    scenarios = np.array(['Normal', 'Peak', 'Event'])
    
    # 2. GENERATE THE CARTESIAN PRODUCT STATE SPACE MAPPING GRID
    # This creates a coordinate mapping matrix (Size: 3 x 3)
    # L_grid and S_grid hold the coordinate indices
    L_grid, S_grid = np.meshgrid(np.arange(len(locations)), np.arange(len(scenarios)), indexing='ij')
    
    # Initialize a 3x3 array to count occurrences for each Cartesian combination
    cartesian_matrix_counts = np.zeros((len(locations), len(scenarios)), dtype=int)
    
    # Dictionaries to quickly map strings to their Cartesian Product index positions
    loc_to_index = {loc: i for i, loc in enumerate(locations)}
    
    cwd = Path.cwd()
    dataSetPath = cwd / "data/dataset.csv" 
    
    print(f"Processing data into Cartesian Product Matrix from: {dataSetPath}\n")
    
    with open(dataSetPath, "r") as dataset:
        # Skip the header row
        header = dataset.readline()
        
        # Read and process rows line-by-line
        for line in dataset:
            parts = line.strip().split(',')
            if len(parts) < 3:
                continue
                
            sys_code = parts[0]
            try:
                capacity = int(parts[1])
                occupancy = int(parts[2])
            except ValueError:
                continue # Skip corrupt data rows
                
            # If the car park is one of the 3 we defined in our Cartesian space
            if sys_code in loc_to_index:
                # Calculate real-time occupancy rate to determine the "Scenario" set element
                occupancy_rate = occupancy / capacity if capacity > 0 else 0
                
                if occupancy_rate <= 0.50:
                    scenario_element = "Normal"
                    scenario_idx = 0
                elif 0.50 < occupancy_rate < 0.95:
                    scenario_element = "Peak"
                    scenario_idx = 1
                else: # occupancy_rate >= 0.95 (Saturated / Overloaded)
                    scenario_element = "Event"
                    scenario_idx = 2
                
                # Look up the row coordinate from our locations set
                location_idx = loc_to_index[sys_code]
                
                # MAP THE ROW DIRECTLY INTO THE CARTESIAN SYSTEM MATRIX COORDINATE (x, y)
                cartesian_matrix_counts[location_idx, scenario_idx] += 1

    # 3. VISUALIZE THE DISCRETE STATE MATRIX
    print("=" * 65)
    print("             CARTESIAN PRODUCT STATE MATRIX VISUALIZATION")
    print("=" * 65)
    print(f"{'Location (Set L)':<15} | {'Normal':<10} | {'Peak':<10} | {'Event':<10}")
    print("-" * 65)
    for i, loc in enumerate(locations):
        print(f"{loc:<15} | {cartesian_matrix_counts[i, 0]:<10} | {cartesian_matrix_counts[i, 1]:<10} | {cartesian_matrix_counts[i, 2]:<10}")
    print("=" * 65)
