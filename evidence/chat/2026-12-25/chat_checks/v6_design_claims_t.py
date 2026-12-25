import math,json,glob,sys,itertools
from fractions import Fraction as F
from statistics import median
S=[(7,14),(10,12),(13,11),(16,10)]; T=[(6,16),(9,13),(12,12),(15,11),(18,10),(21,10),(24,9),(27,9)]
RR={2:[(10.6,12),(5.4,16),(3.7,20),(2.9,24)],2.1:[(10,12),(5.2,16),(3.6,20),(2.8,26)],2.65:[(8,14),(4.2,18),(2.9,24),(2.4,30)],3.2:[(6.7,14),(3.5,22),(2.5,28),(2.1,36)]}
E=lambda r,n:4*2**28/(r**(n-1)*(r-1))

def rad(i,j,k):
    L=2 if i==1 else max(2,1+11*(j+1)/20); L=min(RR,key=lambda q:abs(q-L)); return RR[L][k]
