#P002_RO24_Fibonacci amb variable intermitja.py

anterior = 0
fibonacci = 1
maxim = 100


print("Sèrie de Fibonacci dels ", maxim , "primers nombres\n")
print(0, fibonacci)


while fibonacci < maxim:
    x = fibonacci # x -- variable intermitja
    fibonacci = fibonacci + anterior
    anterior = x
    print(fibonacci)

anterior = 0
fibonacci = 1
maxim = 100
fibonacci_seguent = 1

print()
print(0, fibonacci, end = " ")

while fibonacci_seguent <= maxim:

    fibonacci_seguent = fibonacci + anterior
    anterior = fibonacci # x -- variable intermitja
    fibonacci = fibonacci_seguent
    if fibonacci_seguent < 100:
        print(fibonacci_seguent, end = " ")  

    
    
    
    
    

