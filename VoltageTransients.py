import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

filename = "VoltageTransients.csv"

rows_rendered = 0

data = pd.read_csv(filename)
data = data.set_index("ElectrodeNum")

ax = data.T.plot()
ax.set_xscale('linear')
ax.grid()
ax.set_ylabel('Current (μA)', fontsize=12)
ax.set_xlabel('Pulse width (μs)', fontsize=12)
plt.show()
