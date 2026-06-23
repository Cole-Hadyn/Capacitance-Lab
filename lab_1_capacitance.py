import math
import numpy as np

vR = .1858
vT = 2.109
R = 100
f = 2


vC = math.sqrt((vT)**2 + (vR)**2)


Xc = (R * vC) / vR


C = vR / (2 * np.pi * f *Xc)


print("vC = ", vC)

print("Xc = ", Xc)

print("C = ", C)



# now calc. the theoretical value of capacitance for each trial

Eo = 8.854e-12

A = 0.025

d = 1

for d in range (1,11):
	Ct = (Eo * A) / d
	print("Theoretical capacitance ", d, " = ", Ct)
