km = float(input("Quantidade de Km percorridos: "))
dias = int(input("Quantidade de dias de aluguel: "))
total = (dias * 90) + (km * 0.20)
print(f"O preço total a pagar pelo aluguel é de R${total:.2f}")
