#P001_RO022_Area triangle.py

from math import *

print("Càlcul de l'àrea d'un triangle. Costats en cm, àrea en cm2")
print()

a = int(input("costat a = ")) # int -- tipus de dades int(enter, sencer)
b = int(input("costat b = "))
c = int(input("costat c = "))

t = (a + b + c)/2 # t -- la meitat del perímetre
area = round(sqrt(t*(t-a)*(t-b)*(t-c)),3)

print("Semiperímetre = ",t, "cm")
print("L'àrea del triangle és ", area, "cm2")



