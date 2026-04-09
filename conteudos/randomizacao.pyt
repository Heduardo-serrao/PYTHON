import random

random_int = random.randint(1,10) ## numero inteiro
print(random_int)

random_0_to_1 = random.random()## nao escolhe intervalo e nao pode dar 1
print(random_0_to_1)

random_float = random.uniform(1,10) ## escolhe o intervalo e pode dar de resultado as duas extremidades
print(random_float)

