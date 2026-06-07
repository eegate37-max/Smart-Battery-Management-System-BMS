import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Battery Parameters
capacity = 50 # Ah
rated_capacity = 50 # Ah

soc = 100 # Initial SOC (%)
temperature = 25 # Initial Temperature (°C)

time = np.arange(0, 100)

voltage = []
temp = []
soc_list = []
soh_list = []

for t in time:

# Simulated current draw
current = np.random.uniform(2, 10)

# SOC Calculation
soc = soc - (current / capacity)

if soc < 0:
soc = 0

# Voltage Estimation
battery_voltage = 4.2 - ((100 - soc) * 0.01)

# Temperature Model
temperature += current * 0.05

# SOH Calculation
current_capacity = capacity - (t * 0.01)
soh = (current_capacity / rated_capacity) * 100

# Store Data
voltage.append(battery_voltage)
temp.append(temperature)
soc_list.append(soc)
soh_list.append(soh)

# Create DataFrame
df = pd.DataFrame({
"Time": time,
"Voltage": voltage,
"Temperature": temp,
"SOC": soc_list,
"SOH": soh_list
})

# Save Data
df.to_csv("battery_data.csv", index=False)

print("Battery Data Saved Successfully!")

# SOC Graph
plt.figure(figsize=(8,5))
plt.plot(time, soc_list)
plt.title("SOC vs Time")
plt.xlabel("Time")
plt.ylabel("SOC (%)")
plt.grid(True)
plt.show()

# Temperature Graph
plt.figure(figsize=(8,5))
plt.plot(time, temp)
plt.title("Temperature vs Time")
plt.xlabel("Time")
plt.ylabel("Temperature (°C)")
plt.grid(True)
plt.show()

# Voltage Graph
plt.figure(figsize=(8,5))
plt.plot(time, voltage)
plt.title("Voltage vs Time")
plt.xlabel("Time")
plt.ylabel("Voltage (V)")
plt.grid(True)
plt.show()

# SOH Graph
plt.figure(figsize=(8,5))
plt.plot(time, soh_list)
plt.title("SOH vs Time")
plt.xlabel("Time")
plt.ylabel("SOH (%)")
plt.grid(True)
plt.show()