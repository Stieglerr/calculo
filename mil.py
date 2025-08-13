from math import *

def funcao(x):
    return exp(-x**2) - cos(x)

def phi(x):
    return (cos(x))**0.5

def mil(x0, delta, it):
    if fabs(funcao(x0)) < delta:
        print("k = 0")
        print("raiz =", x0)
        return

    k = 1
    while True:
        x1 = phi(x0)
        if fabs(funcao(x1)) < delta or fabs(x1 - x0) < delta or k > it:
            print("k =", k)
            print("raiz =", x1)
            return
        x0 = x1
        k = k + 1

if __name__ == "__main__":
    x0 = 1
    delta = 0.05
    n = 50
    mil(x0, delta, n)
