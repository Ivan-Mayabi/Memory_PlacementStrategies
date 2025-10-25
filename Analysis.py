import csv
import matplotlib
import warnings
matplotlib.use('TkAgg')
import matplotlib.pyplot as plt
import pandas as pd

warnings.filterwarnings('ignore')

# Write to a final analysis file
with open('analysis.csv','w',newline='') as file:
    data = ['Algorithm','Memory Utilisation','Processes Allocated','Internal Fragmentation Levels']
    
    writer = csv.writer(file)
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