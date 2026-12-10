import numpy as np
from scipy.optimize import linprog

M = np.loadtxt("adjacency-matrix.txt")
n = len(M)

A = M + np.eye(n)
b = np.ones(n)
c = np.ones(n)

ilp = linprog(c, A_ub=-A, b_ub=-b,
              bounds=(0, 1),
              integrality=1,
              method="highs")

print(ilp.x)
print(ilp.fun)

print("\n==============================================\n")

lp = linprog(c, A_ub=-A, b_ub=-b,
             bounds=(0, 1),
             method="highs")

print(lp.x)
print(lp.fun)
print("Integrality gap:", ilp.fun / lp.fun)
