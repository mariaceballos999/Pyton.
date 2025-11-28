#P004_RO25_Paritmetica_03.py
# Exercici 15 llibre mates
# Progressions aritmètiques _ Exercici global
"""
comentaris amb cometes
comentaris més llargs, per exemple bocins de codi
"""

a1 = -203
an = 902.5 #terme enèssim
d = 16.5

n = ((an - a1) / d) + 1
print("n = ",n)
print()

k = n

s = 0
print("n        a          s       \n")

n = 1
while n < k+1:
    a = a1 + (n - 1) * d
    s = a + s
    print(n,"     ",a,"    ",    s)
    #print(s, end = " ")
    n = n + 1
