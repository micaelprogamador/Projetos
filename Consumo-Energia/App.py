print("=== Calculadora de Consumo de Energia ===")

# Entrada de dados
aparelho = input("Nome do aparelho: ")
potencia = float(input("Potência (W): "))
horas = float(input("Horas de uso por dia: "))

# Cálculo
consumo = (potencia * horas * 30) / 1000
custo = consumo * 0.75

# Resultado
print("\n=== Resultado ===")
print(f"Aparelho: {aparelho}")
print(f"Consumo: {consumo:.2f} kWh/mês")
print(f"Custo: R$ {custo:.2f}")