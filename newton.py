from math import *

def funcao(x):
    return x**2 - 2

def derivada(x):
    return 2 * x

def newton(x0, delta, it):
    fx = funcao(x0)

    if abs(fx) > delta:
        k = 1
        fxlinha = derivada(x0)
        x1 = x0 - (fx / fxlinha)
        fx = funcao(x1)

        while abs(fx) > delta and abs(x1 - x0) > delta and k <= it:
            k = k + 1
            x0 = x1
            fxlinha = derivada(x0)
            x1 = x0 - (fx / fxlinha)
            fx = funcao(x1)
        raiz = x1
    else:
        raiz = x0
        k = 0

    print("k =", k)
    print("raiz =", raiz)

if __name__ == "__main__":
    x0 = 10
    delta = 0.01
    it = 5
    newton(x0, delta, it)
