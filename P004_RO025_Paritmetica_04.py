# P004_RO25_Paritmetica_04.py
# Progressions aritmètiques _ Exercici global

print(" Menú Progressió aritmètica    ")
print("=============================== \n")
print("Prem l'opció de càlcul:     \n")
print("Opció 1: darrer terme an ")
print("Opció 2: primer terme a1 ")
print("Opció 3: número de termes n ")
print("Opció 4: diferència o raó d ")
opcio = int(input("prem l'opció entre 1 i 4 "))

if opcio == 1:
    a1 = eval(input("a1 = "))
    n = int(input("n = "))
    d = eval(input("d = "))
    
    iteracions = n
    n = 1
    while n <= iteracions:
        an = a1 + (n-1)*d
        print(round(an,2),end = " ")
        n = n + 1
      
if opcio == 2:
    an = eval(input("an = "))
    n = int(input("n = "))
    d = eval(input("d = "))
    
    iteracions = n
    n = 1
    while n <= iteracions:
        a1 = an - (n-1)*d
        print(round(a1,2),end = " ")
        n = n + 1
if opcio == 3:
    an = eval(input("an = "))
    a1 = eval(input("a1 = "))
    d = eval(input("d = "))
    
    n = ((an-a1)/d) + 1
    
    if n == int(n): # if n.is_integer:
        print("n = ",int(n))
    else:
        print("El número de termes ha de ser un sencer")
    
if opcio == 4:
    pass
    

"""
a1 = -203
an = 902.5
d = 16.5

n = ((an - a1) / d) + 1
print("n = ",n)
print()

k = n

n = 1
s = 0
print("   a          s       \n")

while n < k+1:
    a = a1 + (n - 1) * d
    print(a,"    ",    s)
    s = a + s
    #print(s, end = " ")
    n = n + 1
"""  