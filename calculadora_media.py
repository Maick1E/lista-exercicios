print("Bem vindo vamos calcular sua media")
n1 = float(input("digite o primeira nota:  "))
n2 = float(input("digite o segunda nota:  "))
n3 = n1 + n2 % 2

if n3 >= 70:
    print(f" Sua  media e {n3}, passou ")
else:
    print(f"Sua media e {n3}, nao passou")
