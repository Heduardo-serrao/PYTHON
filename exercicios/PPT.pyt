## um jogo de pedra, papel ou tesoura "PPT"

import random

machine_choise = random.randint(1,3)

user_choise = input('escolha entre: "pedra "papel" "tesoura" ').lower()

if machine_choise == 1: ## maquina escolheu pedra
    pedra = "empatou"
    papel = "ganhou"
    tesoura = "perdeu"

if machine_choise == 2: ## maquina escolheu papel
    pedra = "perdeu"
    papel = "empatou"
    tesoura = "ganhou"

if machine_choise == 3: ## maquina escolheu tesoura
    pedra = "ganhou"
    papel = "perdeu"
    tesoura = "empatou"
    
if user_choise == "pedra":
    resultado = pedra

if user_choise == "tesoura":
    resultado = tesoura

if user_choise == "papel":
    resultado = papel

else:
    print("digite uma opcao valida")

print(resultado)