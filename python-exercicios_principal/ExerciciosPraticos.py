#Verificação de número positivo ou negativo

numero = int(input("Digite um valor: "))

if numero > 0:
    print(numero , "é positivo")
elif numero < 0:
    print(numero , "é negativo")
else:
   print("O número é 0")


#Verificação de maioridade 

idade = int(input("Digite sua idade: "))

if idade >= 18:
    print("Você é maior de idade")
else:
    print("Você é menor de idade")


#Par ou ímpar

numero = int(input("Digite um número: "))

if numero % 2 == 0:
    print("O número é par")
else :
    print("O número é ímpar")


#Classificação de nota

nota = int(input("Digite uma nota: "))

if nota >= 7:
    print("Aprovado!")
elif 5 <= nota < 7:
    print("Recuperação!")
elif nota < 5:
    print("Reprovado!")


#Validador de ano bissexto

ano = int(input("Digite um ano: "))

if (ano % 4 == 0 and ano % 100 != 0) or (ano % 400 == 0):
    print(f"{ano} é um ano bissexto")
else:
    print(f"{ano} não é um ano bissexto")


#Simulador de caixa eletrônico

valor = float(input("Digite o valor a ser sacado: "))

nota100 = valor // 100
valor %= 100

nota50 = valor // 50 
valor %= 50

nota20 = valor // 20
valor %= 20

nota10 = valor // 10 
valor %= 10

nota5 = valor // 5
valor %= 5

nota2 = valor // 2
valor %= 2

print("Notas entregues: ", 
f"\n{nota100} nota(s) de R$100,00",    
f"\n{nota50} nota(s) de R$50,00",
f"\n{nota20} nota(s) de R$20,00",
f"\n{nota10} nota(s) de R$10,00",
f"\n{nota5} nota(s) de R$5,00",
f"\n{nota2} nota(s) de R$2,00"
)


#Conversor de temperatura

temperatura = float(input("Digite a temperatura: "))

unidade = int(input("Selecione a temperatura: \n1 - Celsius \n2 - Fahrenheit\n"))


if unidade == 1:
    print(f"Temperatura em Celsius: {temperatura}° graus")
    celsius_fahrenheit = (temperatura * 9/5) + 32 
    print(f"Temperatura em Fahrenheit: {celsius_fahrenheit}° graus")
if unidade == 2:
    print(f"Temperatura em Fahrenheit: {temperatura}° graus")
    fahrenheit_celsius = (temperatura - 32) * 5/9
    print(f"Temperatura em Celsius: {fahrenheit_celsius}° graus")