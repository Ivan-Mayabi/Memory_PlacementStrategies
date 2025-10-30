import pandas as pd
import csv

# Bring in the processes and memory
memory = pd.read_csv("memory.csv")
process = pd.read_csv("process.csv")

# Add an allocated field
memory['Allocated']='false'
memory['Allocated PID']='none'
memory['Allocated Size']=0

# Go through the process and allocate the one that fits first
"""Condition for first fit: 
- Loop through all the processes
    - Go through the available memory spaces
        - If you fit the memory space..i.e <= to memory space and not allocated yet
            -  Allocate the process to that particular place
            -  Break out and go to next process
        - Else
            -  Continue
"""
for index_p,process_evaluating in process.iterrows():
    for index_m,memory_loc in memory.iterrows():
        value = int(process_evaluating['Size'])-int(memory_loc['Size'])
        if (value<=0) and memory_loc['Allocated']=='false':
            memory.loc[index_m,'Allocated']='True'
            memory.loc[index_m,'Allocated PID']=process.loc[index_p,'PID']
            memory.loc[index_m,'Allocated Size']=process.loc[index_p,'Size']
            break
        else:
            continue

# Get the difference
memory['Difference'] = memory['Size']-memory['Allocated Size']

# Print the two
print('******************************************')
print(f"\t\tFirst Fit\t\t")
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
    data = ['First Fit',memory_utilisation,process_allocation,internal_frag_level]

    writer = csv.writer(file)
    writer.writerow(data)