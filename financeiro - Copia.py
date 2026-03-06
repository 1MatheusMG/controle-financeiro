import matplotlib.pyplot as plt

def main():
    # Solicitar valor recebido
    valor_recebido = float(input("Digite o valor recebido (R$): "))
    
    # Dicionário para armazenar gastos por categoria
    gastos = {}
    
    print("\nDigite os gastos (ou 'sair' para finalizar):")
    while True:
        categoria = input("Categoria do gasto (ou 'sair'): ").strip()
        if categoria.lower() == 'sair':
            break
        
        try:
            valor = float(input(f"Valor gasto em {categoria} (R$): "))
            if categoria in gastos:
                gastos[categoria] += valor
            else:
                gastos[categoria] = valor
        except ValueError:
            print("Valor inválido. Tente novamente.")
    
    # Calcular total gasto
    total_gasto = sum(gastos.values())
    saldo = valor_recebido - total_gasto
    
    # Preparar dados para o gráfico
    labels = list(gastos.keys()) + ['Saldo']
    valores = list(gastos.values()) + [saldo]
    cores = plt.cm.Set3(range(len(labels)))
    
    # Criar gráfico de setores
    plt.figure(figsize=(10, 7))
    plt.pie(valores, labels=labels, autopct='%1.1f%%', colors=cores, startangle=90)
    plt.title(f'Distribuição de Gastos\nValor Recebido: R$ {valor_recebido:.2f} | Total Gasto: R$ {total_gasto:.2f}')
    plt.axis('equal')
    plt.tight_layout()
    
    # Exibir informações
    print("\n" + "="*40)
    print(f"Valor Recebido: R$ {valor_recebido:.2f}")
    print(f"Total Gasto: R$ {total_gasto:.2f}")
    print(f"Saldo: R$ {saldo:.2f}")
    print("\nDetalhes por Categoria:")
    for categoria, valor in gastos.items():
        percentual = (valor / valor_recebido) * 100
        print(f"  {categoria}: R$ {valor:.2f} ({percentual:.1f}%)")
    print("="*40)
    
    plt.show()

if __name__ == "__main__":
    main()