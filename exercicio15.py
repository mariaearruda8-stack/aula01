dias_trabalhados = int(input("Número de dias trabalhados no mês: "))
# 8 horas por dia * R$25 por hora = R$200 por dia trabalhado
salario = dias_trabalhados * 8 * 25
print(f"Trabalhando {dias_trabalhados} dias, o salário final será de R${salario:.2f}")
