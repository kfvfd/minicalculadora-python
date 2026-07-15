numero = input("digite o numero:")
operacao =input("+,-,%,*:")
numero2 =input("digite o numero:")

numero = float(numero)
numero2=float(numero2)

if operacao == "+":
    resultado=numero + numero2
elif operacao =="-":
    resultado = numero - numero2
elif operacao=="%":
    resultado = numero % numero2
elif operacao =="*":
    resultado = numero * numero2
else:
    print("operacao invalita tente de novo")
    resultado = None
print(numero,operacao,numero2, "=",resultado)

