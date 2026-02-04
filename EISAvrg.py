import pandas as pd
import numpy as np
import os
import matplotlib.pyplot as plt

def plotEIS(frequency, magnitude, phase, magErr=[], phaseErr=[], output=""):

    fig, ax1 = plt.subplots()
    if(len(magErr)==0):
        ax1.plot(frequency, magnitude, "bo-")
    else:
        ax1.errorbar(x=frequency, y=magnitude, yerr=magErr, fmt="bo-", capsize=2, elinewidth=1.1)
    ax1.set_xlabel('Frequency (Hz)')
    ax1.set_ylabel('Z (Ω)', color='tab:blue')
    ax1.tick_params(axis='y', labelcolor='tab:blue')
    ax1.set_xscale('log')
    ax1.set_yscale('log')
    if len(magErr) == 0:
        ylim_max = max(np.max(magnitude), 10000)
    else:
        mag = np.asarray(magnitude)
        err = np.asarray(magErr)
        if err.ndim == 0:
            err = np.full_like(mag, err)
        ylim_max = np.max(mag + err)
    ax1.set_ylim(1, max(ylim_max * 1.1, 10000))

    ax2 = ax1.twinx()
    ax2.set_ylim(0, 90)
    if(len(phaseErr)==0):
        ax2.plot(frequency, phase, "r^--")
    else:
        ax2.errorbar(x=frequency, y=phase, yerr=phaseErr, fmt="r^--", capsize=2, elinewidth=0.9)
    ax2.set_ylabel('-Phase (°)', color='tab:red')  # we already handled the x-label with ax1
    ax2.tick_params(axis='y', labelcolor='tab:red')
    
    fig.tight_layout()  # otherwise the right y-label is slightly clipped
    if(len(output)==0):
        plt.show()
    else:
        plt.savefig(output)
        print(f"Saved plot to {output}")


deviceId: str = input("Enter deviceId: ").strip()
dir = f'./Data/{deviceId}/EIS/'
if not os.path.isdir(dir+"plots/"):
    os.makedirs(dir+"plots/")
size = len(os.listdir(dir))
frequency = []
magnitudes = []
phases = []
i = 0
for file in os.listdir(dir):
    if os.path.isdir(dir + file):
        continue
    if "exclude" in file:
        continue
    filename = os.fsdecode(file)
    df = pd.read_csv(dir + filename, sep=',')
    if(len(df.columns) == 1):
        df = pd.read_csv(dir + filename, sep=';')
    if 'Z (Ω)' in df.columns:
        magnitudes.append(df['Z (Ω)'].values)
    else:
        magnitudes.append(df["Z' (Ω)"].values / np.cos(-df['-Phase (°)']))
    frequency = df['Frequency (Hz)'].values
    phases.append(df["-Phase (°)"].values)

#print(df.columns)

magnitudes = np.array(magnitudes)
phases = np.array(phases)
#print(frequency)
#print(magnitudes.mean(axis=0))
#print(phases.mean(axis=0))
plotEIS(frequency, magnitudes.mean(axis=0), phases.mean(axis=0), magErr=magnitudes.std(axis=0), phaseErr=phases.std(axis=0), output=dir+"plots/EIS Average.png")
