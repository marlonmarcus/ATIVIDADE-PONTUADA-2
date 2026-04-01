import os
import time

os.system("cls")

codigo_array = [1, 2, 3, 4, 5, 6, 7]
nome_array = ["Hemograma completo", "Raio-X", "Ultrassonografia", "Eletrocardiograma", "Tomografia", "Ressonância Magnética", "Exame de Glicose"]
valor_array = [25, 12, 50, 80, 160, 310, 600]
soma_valores = 0
outro_exame = 0
pedido = []
pagamento = 0

while True:
    
    print("""----- SEJA BEM-VINDO AO HOSPITAL VIDA PLENA -----
      SELECIONE O EXAME QUE DESEJA REALIZAR
      
      1 - Hemograma Completo
      2 - Raio-X
      3 - Ultrassonografia
      4 - Eletrocardiograma
      5 - Tomografia
      6 - Ressonância Magnética
      7 - Exame de Glicose""")

    opcao = int(input("Digite o código do exame desejado(1-7): "))
    match opcao:
        case 1|2|3|4|5|6|7:
            indice = opcao - 1
            pedido.append(indice)
            soma_valores += valor_array [indice]
            print(f"Você selecionou {nome_array[indice]}.")
        case _:
            print("Código inválido, tente novamente!")
    outro_exame = int(input("Você deseja selecionar mais algum exame? (Use 0 para encerrar e 1 para continuar): "))
    
    if outro_exame == 0:
        break

print("""----- PAGAMENTO -----
    1 - Convênio (desconto de 15% sobre o valor total).
    2 - Particular (sem desconto).
    3 - Cartão de crédito (acréscimo de 8% sobre o valor total).
""")
pagamento = int(input("Selecione o tipo de pagamento: "))

if pagamento == 1:
    print("Você selecionou a opção de convênio e recebeu 15% de desconto.")
    valor_desconto = soma_valores * 0.15
    valor_final = soma_valores - valor_desconto
    
elif pagamento == 2:
    print("Você selecionou a opção de pagamento particular (sem desconto).")
    valor_final = soma_valores
    valor_desconto = 0
elif pagamento == 3:
    print("Você selecionou a opção de Cartão de Crédito e recebeu 8% de desconto.")
    valor_desconto = soma_valores * 0.08
    valor_final = soma_valores - valor_desconto
    
print("\n ----- RESULTADO FINAL -----")
for i in pedido:
    print(f"Exames escolhidos é: {nome_array[i]}")
for i in pedido:
    print(f"Códigos escolhidos é: {codigo_array[i]}")
print(f"O valor sem desconto foi de R$: {[soma_valores]}")
print(f"A forma de pagamento é: {pagamento}")
print(f"O valor do desconto é {valor_desconto}")
print(f"O valor total a pagar é R${valor_final}")