##basicamente uma struct em C 
# Ex: somar total gasto por cliente a partir de pedidos
pedidos = [
    {"cliente": "Ana", "valor": 120.0},
    {"cliente": "Bruno", "valor": 80.0},
    {"cliente": "Ana", "valor": 45.0},
]

totais_por_cliente = {}

for pedido in pedidos:
    cliente = pedidos["cliente"]
    valor = pedidos["valor"]
    totais_por_cliente[cliente] = totais_por_cliente.get(cliente, 0) + valor

print(totais_por_cliente)  # {'Ana': 165.0, 'Bruno': 80.0}