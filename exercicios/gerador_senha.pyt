##um gerador de senhas usando a propriedade random

import random
leters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
simbolos = ['@', '#', '$', '%']

print("bem vindo ao gerador de senhas aleatorio, escola o tamanho e tipo da senha")
num_letras = int(input("quantas letras? "))
num_numeros = int(input("quantos numeros? "))
num_simbolos = int(input("quantos simbolos"))

senha_lista = []
for I in range(0, num_letras):
    senha_lista.append(random.choice(leters))

for I in range(0 , num_numeros):
    senha_lista.append(random.choice(numbers))

for i in range(0, num_simbolos):
    senha_lista.append(random.choice(simbolos))

senha = ""
for I in senha_lista:
    senha += I

print(f"sua senha eh {senha} ")