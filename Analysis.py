import csv
import matplotlib
import warnings
matplotlib.use('TkAgg')
import matplotlib.pyplot as plt
import pandas as pd
import random

warnings.filterwarnings('ignore')

# Write to a final analysis file
with open('analysis.csv','w',newline='') as file:
    data = ['Algorithm','Memory Utilisation','Processes Allocated','Internal Fragmentation Levels']
    
    writer = csv.writer(file)
    writer.writerow(data)

# Ask how many memory addresses you have
addresses = int(input("How many memory addresses do you have?\n"))

# Ask how many processes you have
processes = int(input("How many processes would you like to simulate?\n"))

# Write memory addresses to the file
with open('memory.csv','w',newline='') as file:
    data=['Address','Size']

    writer = csv.writer(file)
    writer.writerow(data)

    for address in range(addresses):
        """We need an address to sendand we need size
        - Addres_to_send => 0x str(address)
        - Size => random
        - Write to file"""
        address_to_send = "0x"+str(address)
        size = random.randint(0,1024)

        data=[address_to_send,size]
        writer.writerow(data)


# Write processes to the file
with open('process.csv','w',newline='') as file:
    data=['PID','Size']

    writer = csv.writer(file)
    writer.writerow(data)

    for process in range(processes):
        """We need the size:
        - The size can be a random integer"""
        size = random.randint(0,1024)

        data=[process,size]
        writer.writerow(data)

import first_fit
import best_fit
import worst_fit

analysis=pd.read_csv('analysis.csv')

# Print the analysis
print('***********************************************************************************')
print(f"\t\t\t\t\tAnalysis")
print('***********************************************************************************')
print(analysis)

# Draw a graph from this
analysis.plot(x='Algorithm',kind='bar',title='Graph of Analysed Percentages against Different Placement Algorithms',legend=True)
plt.xlabel('Algorithm')
plt.ylabel('Percentage')
plt.show()