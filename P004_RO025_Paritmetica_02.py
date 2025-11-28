#P004_RO25_Paritmetica_02.py
# Exercici 2 llibre mates

a1 = float(input("a1= "))
d = float(input("d= "))
n_termes = int(input("n= "))
n = 1
while n < 33:
    an = a1 + (n-1) * d
    print(round(an,2),end = " ")
    n = n + 1
    