preco = float(input("Digite o preço do produto: R$"))
desconto = preco * 0.05
preco_promocional = preco - desconto
print(f"O produto custava R${preco:.2f}, com o desconto de 5% vai custar R${preco_promocional:.2f}")
