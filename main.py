import csv

def carregar_dados(arquivo_csv):
    with open(arquivo_csv, 'r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        dados = list(reader)
    return dados

def agrupar_por_genero(dados):
    print("\n" + "="*60)
    print("JOGOS AGRUPADOS POR GÊNERO (TOP 10)")
    print("="*60)
    
    generos = {}
    
    for jogo in dados:
        genero = jogo.get('Genre', 'Desconhecido')
        nome = jogo.get('Name', 'Sem nome')
        
        if genero not in generos:
            generos[genero] = []
        generos[genero].append(nome)
    
    generos_lista = [(genero, jogos) for genero, jogos in generos.items()]
    generos_ordenados = sorted(generos_lista, key=lambda x: len(x[1]), reverse=True)[:10]
    
    for i, (genero, jogos) in enumerate(generos_ordenados, 1):
        print(f"{i}. {genero}: {len(jogos)} jogos")
    
    print("\nPressione ENTER para continuar...")
    input()

def top_jogos_por_vendas(dados):
    print("\n" + "="*60)
    print("TOP 20 JOGOS MAIS VENDIDOS NO MUNDO")
    print("="*60)
    
    jogos_com_vendas = []
    for jogo in dados:
        vendas = float(jogo.get('Global_Sales', 0))
        nome = jogo.get('Name', 'Sem nome')
        plataforma = jogo.get('Platform', 'N/A')
        ano = jogo.get('Year', 'N/A')
        jogos_com_vendas.append((nome, plataforma, ano, vendas))
        
    jogos_ordenados = sorted(jogos_com_vendas, key=lambda x: x[3], reverse=True)[:20]
    
    print(f"{'#':<4} {'Nome':<40} {'Plataforma':<12} {'Ano':<6} {'Vendas (M)'}")
    print("-" * 80)
    
    for i, (nome, plataforma, ano, vendas) in enumerate(jogos_ordenados, 1):
        nome_truncado = nome[:37] + "..." if len(nome) > 40 else nome
        print(f"{i:<4} {nome_truncado:<40} {plataforma:<12} {ano:<6} {vendas:.2f}M")
    
    print("\nPressione ENTER para continuar...")
    input()

def comparar_plataformas(dados):
    print("\n" + "="*60)
    print("COMPARAÇÃO DE VENDAS POR PLATAFORMA")
    print("="*60)
    
    vendas_plataforma = {}
    
    for jogo in dados:
        plataforma = jogo.get('Platform', 'N/A')
        vendas = float(jogo.get('Global_Sales', 0))
        
        if plataforma not in vendas_plataforma:
            vendas_plataforma[plataforma] = {'total': 0.0, 'count': 0}
        
        vendas_plataforma[plataforma]['total'] += vendas
        vendas_plataforma[plataforma]['count'] += 1
    
    resultados = []
    for plataforma, info in vendas_plataforma.items():
        media = info['total'] / info['count'] if info['count'] > 0 else 0
        resultados.append((plataforma, info['total'], info['count'], media))
    
    resultados_ordenados = sorted(resultados, key=lambda x: x[1], reverse=True)[:15]
    
    print(f"{'Plataforma':<12} {'Total Vendas (M)':<20} {'Qtd Jogos':<12} {'Média (M)'}")
    print("-" * 70)
    
    for plataforma, total, count, media in resultados_ordenados:
        print(f"{plataforma:<12} {total:<20.2f} {count:<12} {media:.2f}M")
    
    print("\nPressione ENTER para continuar...")
    input()

def pesquisar_jogos(dados):
    print("\n" + "="*60)
    print("PESQUISAR JOGOS POR MÚLTIPLOS CRITÉRIOS")
    print("="*60)
    
    print("\nDigite os critérios de busca (deixe em branco para ignorar):")
    nome = input("Nome do jogo (parcial): ").strip().lower()
    genero = input("Gênero: ").strip()
    plataforma = input("Plataforma: ").strip()
    ano = input("Ano de lançamento: ").strip()

    resultados = []
    
    for jogo in dados:
        nome_jogo = jogo.get('Name', '').lower()
        genero_jogo = jogo.get('Genre', '')
        plataforma_jogo = jogo.get('Platform', '')
        ano_jogo = jogo.get('Year', '')
        
        atende = True
        if nome and nome not in nome_jogo:
            atende = False
        if genero and genero.lower() != genero_jogo.lower():
            atende = False
        if plataforma and plataforma.upper() != plataforma_jogo.upper():
            atende = False
        if ano and ano != ano_jogo:
            atende = False
        
        if atende:
            resultados.append(jogo)
    
    print(f"\n {len(resultados)} jogo(s) encontrado(s):\n")
    
    for i, jogo in enumerate(resultados[:20], 1):
        nome = jogo.get('Name', 'N/A')
        genero = jogo.get('Genre', 'N/A')
        plataforma = jogo.get('Platform', 'N/A')
        ano = jogo.get('Year', 'N/A')
        vendas = jogo.get('Global_Sales', 'N/A')
        print(f"{i}. {nome}")
        print(f"   Gênero: {genero} | Plataforma: {plataforma} | Ano: {ano} | Vendas: {vendas}M")
    
    if len(resultados) > 20:
        print(f"\n... e mais {len(resultados) - 20} resultado(s)")
    
    print("\nPressione ENTER para continuar...")
    input()

def conjuntos_editoras(dados):
    print("\n" + "="*60)
    print("EDITORAS POR REGIÃO")
    print("="*60)
    
    editoras_na = set()
    editoras_eu = set()
    editoras_jp = set()
    
    for jogo in dados:
        editora = jogo.get('Publisher', 'Unknown')
        vendas_na = float(jogo.get('NA_Sales', 0))
        vendas_eu = float(jogo.get('EU_Sales', 0))
        vendas_jp = float(jogo.get('JP_Sales', 0))
        
        if vendas_na > 0:
            editoras_na.add(editora)
        if vendas_eu > 0:
            editoras_eu.add(editora)
        if vendas_jp > 0:
            editoras_jp.add(editora)

    total_editoras = len(editoras_na) + len(editoras_eu) + len(editoras_jp)
            
    print(f"\nTotal de editoras por região:")
    print(f"  América do Norte: {len(editoras_na)} editoras")
    print(f"  Europa: {len(editoras_eu)} editoras")
    print(f"  Japão: {len(editoras_jp)} editoras")
    print(f"\n Total de editoras: {total_editoras}")
    
    todas_regioes = editoras_na & editoras_eu & editoras_jp
    print(f"\n Editoras presentes em TODAS as regiões: {len(todas_regioes)}")
    print(f"  Exemplos: {', '.join(list(todas_regioes)[:5])}")

    
    print("\nPressione ENTER para continuar...")
    input()


def exibir_menu():
    print("\n" + "="*60)
    print(" "*15 + "ANÁLISE DE VIDEO GAMES")
    print("="*60)
    print("1. Agrupar jogos por gênero (TOP 10)")
    print("2. Jogos mais vendidos no mundo (TOP 20)")
    print("3. Comparar vendas por plataforma")
    print("4. Editoras por região")
    print("5. Pesquisar jogos")
    print("6. Sair")
    print("="*60)


def main():
    dados_jogos = carregar_dados('vgsales.csv')
    
    while True:
        exibir_menu()
        opcao = input("\nEscolha uma opção: ").strip()
        
        if opcao == '1':
            agrupar_por_genero(dados_jogos)
        elif opcao == '2':
            top_jogos_por_vendas(dados_jogos)
        elif opcao == '3':
            comparar_plataformas(dados_jogos)
        elif opcao == '4':
            conjuntos_editoras(dados_jogos)
        elif opcao == '5':\
            pesquisar_jogos(dados_jogos)
        elif opcao == '6':
            print("\nPrograma encerrado...")
            break
        else:
            print("\nOpção inválida! Tente novamente.")

main()