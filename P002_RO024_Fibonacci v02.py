
fibonacci_anterior = 0
fibonacci = 1
n = 1
while n <= 10 :
    fibonacci_seguent = fibonacci + fibonacci_anterior
    print(fibonacci, end = " ")
    fibonacci_anterior = fibonacci
    fibonacci = fibonacci_seguent
    n = n + 1
    