import csv
import pandas as pd
import matplotlib.pyplot as plt

# Get the size in bytes of the entire Memory and OS
memory_size = int(input("What is the size of the memory in bytes?\n"))
os_allocated = int(input("What size of the memory is occupied by the Operating System?\n"))

# Get the size of the program in the processor
processor = int(input("What is the size of the program that should be in the processor?\n"))
