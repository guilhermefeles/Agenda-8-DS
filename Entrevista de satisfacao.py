excelente = 0
ruim = 0

#alterar para range(1, 51) para 50 entrevistados
for i in range(1, 11):
    print(f"\n--- Entrevistado {i} ---")
    nome = input("Nome: ")
    idade = input("Idade: ")
    print("Opinião sobre o atendimento:")
    print("1 - EXCELENTE")
    print("2 - BOM")
    print("3 - RUIM")
    opiniao = int(input("Digite sua opinião (1, 2 ou 3): "))

#se a opniao for Excelente soma 1 em excelente
    if opiniao == 1:
        excelente += 1
#se a opniao for Ruim soma 1 em ruim
    elif opiniao == 3:
        ruim += 1

print("\n===== RESULTADO DA PESQUISA =====")
print(f"Respostas EXCELENTE: {excelente}")
print(f"Respostas RUIM: {ruim}")
