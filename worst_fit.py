import pandas as pd
import csv

# Bring in the processes and memory
memory = pd.read_csv("memory.csv")
process = pd.read_csv("process.csv")

# Add an allocated field
memory['Allocated']='false'
memory['Allocated PID']='none'
memory['Allocated Size']=0

# Get the one that will fit worst in a certain location
"""Criteria for worst fit
    - Go through the processes
        - Get the difference between the one that you want to place and the memory slots available
        - Pick the index of the one that gives you the largest difference and is not yet allocated
        - Set the allocated if there is an index
"""
for index,process_allocated in process.iterrows():
    memory['Difference'] = memory['Size'] - process_allocated['Size']

    mask = (memory['Difference']>=0)
    Possible = memory[mask]

    mask = (Possible['Allocated']=='false')
    Possible = Possible[mask]

    if len(Possible)>0:
        least = Possible['Difference'].idxmax()
    
        memory.loc[least,'Allocated']='True'
        memory.loc[least,'Allocated PID']=process_allocated['PID']
        memory.loc[least,'Allocated Size']=process_allocated['Size']

# Check the result
memory['Difference'] = memory['Size']-memory['Allocated Size']

# Printing the memory
print('******************************************')
print(f"\t\tWorst Fit\t\t")
print('******************************************')
print(memory)

# Analysis:
"""Analysis
a) Memory Utilisation:
    - Count number of allocated sections
    - Divide by the number of memory slots
    - Make a percentage
b) Successful Process Allocation Number
    - Count number of allocated processes
    - Divide by the number of processes
    - Make a percentage
c) Internal Fragmentation Level
    - Get the sum available size of the memory
    - Get the sum of the differences
    - Divide the two sums
    - Make a percentage
"""

# Memory Utilisation
util_mask = memory['Allocated']=='True'
utilised = memory[util_mask]

memory_utilisation = (len(utilised)/len(memory))*100
print("Memory Utilisation: "+str(memory_utilisation))

process_allocation = (len(utilised)/len(process))*100
print("Process Allocation: "+str(process_allocation))

internal_frag_level = (memory['Difference'].sum() / memory['Size'].sum())*100
print("Internal Fragmentation Percentage: "+str(internal_frag_level))

# Write to the  analysis file
with open('analysis.csv','a',newline='') as file:
    data = ['Worst Fit',memory_utilisation,process_allocation,internal_frag_level]

    writer = csv.writer(file)
    writer.writerow(data)