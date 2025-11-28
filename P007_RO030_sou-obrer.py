#P007_RO030_sou-obrer.py

hores = float(input("hores = "))
preu_hora = float(input("Preu per hora = "))
reduccions = float(input("reduccions = "))

if hores <= 40:
    sou_setmana = (preu_hora * hores) - reduccions
else:
    sou_setmana = (preu_hora * 40) - reduccions + (1.5 * preu_hora * (hores - 40))

print("sou setmanal net = ",sou_setmana)

