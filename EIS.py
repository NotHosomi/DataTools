import pandas as pd
import numpy as np
import os
import matplotlib.pyplot as plt
import math

def plotEIS(frequency, magnitude, phase, magErr=[], phaseErr=[], output="", title="", z1=[]):

    fig, ax1 = plt.subplots()
    if(len(magErr)==0):
        ax1.plot(frequency, magnitude, "bo-")
        if(len(z1)>0):
            ax1.plot(frequency, z1, "o-", color='orange')
    else:
        ax1.errorbar(frequency, magnitude, "bo-", capsize=1)
    if(title!=""):
        plt.title = title
    ax1.set_xlabel('Frequency (Hz)')
    ax1.set_ylabel('Z (Ω)', color='tab:blue')
    ax1.tick_params(axis='y', labelcolor='tab:blue')
    ax1.set_xscale('log')

    #ax1.set_ylim(0, min(np.max(magnitude), 10000)) # arbitrary limit for what I consider a "valid" electrode

    ax2 = ax1.twinx()
    if(len(phaseErr)==0):
        ax2.plot(frequency, phase, "r^--")
    else:
        ax1.errorbar(frequency, phase, "r^--", capsize=1)
    ax2.set_ylabel('-Phase (°)', color='tab:red')  # we already handled the x-label with ax1
    ax2.tick_params(axis='y', labelcolor='tab:red')
    
    fig.tight_layout()  # otherwise the right y-label is slightly clipped
    if(len(output)==0):
        plt.show()
    else:
        plt.savefig(output)
    plt.close()


deviceId: str = input("Enter deviceId: ").strip()
dir = f'./Data/{deviceId}/EIS/'
if not os.path.isdir(dir+"plots/"):
    os.makedirs(dir+"plots/")
size = len(os.listdir(dir))
i = 0
for file in os.listdir(dir):
    if os.path.isdir(dir + file):
        continue
    filename = os.fsdecode(file)
    df = pd.read_csv(dir + filename, sep=',')
    if(len(df.columns) == 1):
        df = pd.read_csv(dir + filename, sep=';')
    #print(df)
    frequency = df['Frequency (Hz)'].values
    
    magnitude = []
    if 'Z (Ω)' in df.columns:
        magnitude = df['Z (Ω)'].values
    else:
        magnitude = df["Z' (Ω)"].values / np.cos(-(df['-Phase (°)'].values * (math.pi / 180)))
    realComponent = df["Z' (Ω)"].values
    phase = df["-Phase (°)"]
    plotEIS(frequency, magnitude, phase, title=file, output=dir+"plots/"+filename+".png")#, z1=realComponent)


