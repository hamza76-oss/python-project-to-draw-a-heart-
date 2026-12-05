import math
from turtle import*
def hearta(K):
    return 15*math.sin(K)**3
def heartb(K) :
    return 12*math.cos(K)-5*\
    math. cos (2*K) -2*\
    math.cos (3*K)-\
    math.cos (4*K)
speed (90000)
bgcolor ('black')
for i in range(9000):
    goto(hearta (i)*20, heartb(i)*20)
    for j in range(5):
        color("#5A81F5")
        goto(0,0)