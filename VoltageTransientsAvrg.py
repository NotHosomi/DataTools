import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

filename = "VoltageTransients.csv"

rows_rendered = 0

# A=πr2
# in cm^2
area = 3.14159265359 * pow(80/10000.0, 2)




# Q = I*t
# return value in mC / cm^2
def CalcCIL(current, time):
    return ((current/1000000.0) * (time/1000000) / area) * 1000


data = pd.read_csv(filename)
data = data.set_index("ElectrodeNum")

x = [100, 200, 400, 1000]
matrix = data.to_numpy()
for col in range(0,matrix.shape[1]):
    for row in range(0,matrix.shape[0]):
        matrix[row,col] = CalcCIL(matrix[row,col], x[col])


y = matrix.mean(axis=0)
yerr = matrix.std(axis=0)


print(x)
print(y)
print(yerr)

plt.errorbar(x, y, yerr, fmt='o-', ecolor='#FFA500', elinewidth=1.2, capsize=5, capthick=1.2)
plt.grid()
plt.ylabel('Charge limit (mC/cm²)', fontsize=12)
plt.xlabel('Pulse width (μs)', fontsize=12)
plt.show()
