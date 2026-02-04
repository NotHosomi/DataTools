import pandas as pd
import numpy as np
from scipy.integrate import trapezoid
import os
import matplotlib.pyplot as plt

def PlotCV(dir, filename):
    # Load your CV data (replace with your actual data loading)
    df = pd.read_csv(dir+filename, sep=';')
    if(len(df.columns)==1):
        df = pd.read_csv(filename, sep=',')
    df = df[df['Scan'] > 1]
    # Extract current and potential data
    df['WE(1).Current (A)'] = df['WE(1).Current (A)']*1000/area
    plt.scatter(df['WE(1).Potential (V)'].values, df['WE(1).Current (A)'].values, marker='1', s=0.5)
    plt.ylabel("Normalised Current (mA/cm²)")
    plt.xlabel("Voltage (V)")
    plt.savefig(dir+"plots/"+filename+".png")
    plt.close()
    plt.clf()

area = 3.14159265359 * pow(80/10000.0, 2) # cm^2

def CSC_old(filename):
    # Load your CV data (replace with your actual data loading)
    df = pd.read_csv(filename, sep=';')
    if(len(df.columns)==1):
        df = pd.read_csv(filename, sep=',')
    # Drop the first loop
    df = df[df['Scan'] > 1]

    # Extract current and potential data
    df['WE(1).Current (A)'] = df['WE(1).Current (A)'] / area
    current = df['WE(1).Current (A)'].values  # Replace with your current column name
    potential = df['WE(1).Potential (V)'].values  # Replace with your potential column name

    CVarea = trapezoid(current, x=potential) # CV/s

    sweep_rate = 0.15
    print("Total charge" + str(CVarea / sweep_rate) + "\n")
    return 1000 * (CVarea / sweep_rate) / area # mC/cm^2

def CSC(filename):
    # Load your CV data (replace with your actual data loading)
    df = pd.read_csv(filename, sep=';')
    if(len(df.columns)==1):
        df = pd.read_csv(filename, sep=',')
    # Drop the first loop
    df = df[df['Scan'] > 1]

    # Extract current and potential data
    df['WE(1).Current (A)'] = df['WE(1).Current (A)'] / area
    current = df['WE(1).Current (A)'].values  # Replace with your current column name
    potential = df['WE(1).Potential (V)'].values  # Replace with your potential column name

    last_split = 0
    topHalves = 0
    botHalves = 0
    topArea = 0
    botArea = 0
    for i in range(1,potential.shape[0]):
        if(botHalves > topHalves):
            # rising
            if(potential[i] < potential[i-1]):
                halflooparea = trapezoid(current[last_split:i-1], x=potential[last_split:i-1])
                topArea += halflooparea
                topHalves += 1
                last_split = i-1
        else:
            if(potential[i] > potential[i-1]):
                halflooparea = trapezoid(current[last_split:i-1], x=potential[last_split:i-1])
                botArea += halflooparea
                botHalves += 1
                last_split = i-1
    botArea = trapezoid(current[last_split:], x=potential[last_split:])
    botHalves += 1
    CVarea = topArea/topHalves + botArea/botHalves

    sweep_rate = 0.15
    print("Total charge" + str(CVarea / sweep_rate) + "\n")
    capacity = 1000 * (CVarea / sweep_rate) / area # mC/cm^2
    return capacity

dir = 'Data/D2L/CV/'
if not os.path.isdir(dir+"plots/"):
    os.makedirs(dir+"plots/")
samples = []
samples2 = []
for file in os.listdir(dir):
    if os.path.isdir(dir + file):
        continue
    filename = os.fsdecode(file)
    PlotCV(dir, filename)
    if "exclude" in file:
        continue
    samples.append(CSC(dir + filename))
    samples2.append(CSC_old(dir + filename))

samples = np.array(samples)
print(samples)
print("Mean " + str(samples.mean()) +  " mC/cm²")
print("stdev " + str(samples.std()))

samples2 = np.array(samples2)
print(samples2)
print("Mean " + str(samples2.mean()) +  " mC/cm²")
print("stdev " + str(samples2.std()))
