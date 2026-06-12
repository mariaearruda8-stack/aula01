largura = float(input("Largura da parede (metros): "))
altura = float(input("Altura da parede (metros): "))
area = largura * altura
tinta = area / 2
print(f"Área a ser pintada: {area:.2f}m²")
print(f"Quantidade de tinta necessária: {tinta:.1f} litros")
