from math import *
def funcao(x):
        return exp(-x**2) - cos(x)
def bisseccao(a,b,delta,n):
    k = 0
    if(fabs(b-a)<delta):
        print ('Raiz=', a)
    else:
        while(fabs(b-a)>delta and k<n):
            k = k+1
            finicio = funcao(a)
            meio = (a+b)/2
            fmeio = funcao(meio)
            if (finicio*fmeio<0):
                b = meio
            else: 
                a = meio
        print ("k = ", k)
        print ("Raiz = ", meio)
if __name__ == "__main__":
    a = 1
    b = 2
    delta = 0.01 
    n = 50
    bisseccao(a,b,delta,n)