#P002_RO025_cilindre.py

pi = 3.1416

radi = int(input("radi en cm = "))
altura = int(input("altura en cm = "))

area = (2*(pi*pow(radi,2))) + ((2*pi*radi)*altura)
volum = pi*pow(radi,2)*altura

print("area = ",round(area, 2), " cm2") 
print("volum = ",round(volum, 3), "cm3")