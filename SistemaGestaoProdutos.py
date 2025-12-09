# Estruturas de dados principais
produtos_lista = []
codigos = set()
categorias = ('Alimentos', 'Limpeza', 'Bebidas', 'Eletrônicos', 'Vestuário')

# Função para limpar a tela (visual)
def limpar_tela():
    print('\n' * 2)

# Função para exibir o menu principal
def exibir_menu():
    print('=' * 50)
    print('SISTEMA DE GESTÃO DE PRODUTOS'.center(50))
    print('=' * 50)
    print('1 - Cadastrar produto')
    print('2 - Listar produtos')
    print('3 - Buscar produto')
    print('4 - Atualizar produto')
    print('5 - Excluir produto')
    print('6 - Relatório por categoria')
    print('7 - Produtos com estoque baixo')
    print('8 - Valor total do estoque')
    print('0 - Sair')
    print('=' * 50)

# Função para cadastrar um novo produto
def cadastrar_produto():
    print('\n--- CADASTRAR PRODUTO ---')
    
    try:
        codigo = int(input('Digite o código do produto: '))
    except ValueError:
        print('ERRO: Código inválido! Digite apenas números.')
        return
    
    if codigo in codigos:
        print('ERRO: Código já existente! Use outro código.')
        return
    
    nome = input('Digite o nome do produto: ').strip()
    
    if not nome:
        print('ERRO: Nome não pode ser vazio!')
        return
    
    try:
        preco = float(input('Digite o preço do produto (R$): '))
        if preco < 0:
            print('ERRO: Preço não pode ser negativo!')
            return
            
        quantidade = int(input('Digite a quantidade em estoque: '))
        if quantidade < 0:
            print('ERRO: Quantidade não pode ser negativa!')
            return
    except ValueError:
        print('ERRO: Preço ou quantidade inválidos!')
        return

    print(f'\nCategorias disponíveis: {", ".join(categorias)}')
    categoria = input('Digite a categoria do produto: ').capitalize()

    if categoria not in categorias:
        print('ERRO: Categoria inválida! Produto não cadastrado.')
        return

    # Criando o dicionário do produto
    produto = {
        'Código': codigo,
        'Nome': nome,
        'Preço': preco,
        'Quantidade': quantidade,
        'Categoria': categoria
    }

    codigos.add(codigo)
    produtos_lista.append(produto)
    print('SUCESSO: Produto cadastrado com sucesso!')

# Função para listar todos os produtos
def listar_produtos():
    if not produtos_lista:
        print('\nNenhum produto cadastrado.')
        return
    
    print('\n--- LISTA DE PRODUTOS ---')
    print('-' * 90)
    print(f'{"Código":<8} {"Nome":<20} {"Preço":<12} {"Quantidade":<12} {"Categoria":<15}')
    print('-' * 90)
    
    for p in produtos_lista:
        print(f"{p['Código']:<8} {p['Nome']:<20} R$ {p['Preço']:<9.2f} {p['Quantidade']:<12} {p['Categoria']:<15}")
    
    print('-' * 90)
    print(f'Total de produtos cadastrados: {len(produtos_lista)}')

# Função para buscar um produto por código
def buscar_produto():
    try:
        codigo = int(input('\nDigite o código do produto: '))
    except ValueError:
        print('ERRO: Código inválido!')
        return

    for p in produtos_lista:
        if p['Código'] == codigo:
            print('\nProduto encontrado:')
            print('-' * 50)
            print(f"Código: {p['Código']}")
            print(f"Nome: {p['Nome']}")
            print(f"Preço: R$ {p['Preço']:.2f}")
            print(f"Quantidade em estoque: {p['Quantidade']}")
            print(f"Categoria: {p['Categoria']}")
            print(f"Valor total: R$ {p['Preço'] * p['Quantidade']:.2f}")
            print('-' * 50)
            return
    
    print('ERRO: Produto não encontrado.')

# Função para atualizar informações de um produto
def atualizar_produto():
    try:
        codigo = int(input('\nDigite o código do produto que deseja alterar: '))
    except ValueError:
        print('ERRO: Código inválido!')
        return

    produto_encontrado = None
    for p in produtos_lista:
        if p['Código'] == codigo:
            produto_encontrado = p
            break
    
    if not produto_encontrado:
        print('ERRO: Produto não encontrado.')
        return
    
    print(f"\nProduto atual:")
    print(f"Nome: {produto_encontrado['Nome']}")
    print(f"Preço: R$ {produto_encontrado['Preço']:.2f}")
    print(f"Quantidade: {produto_encontrado['Quantidade']}")
    print(f"Categoria: {produto_encontrado['Categoria']}")
    
    print('\nOpções para alterar: Nome, Preço, Quantidade, Categoria')
    info_produto = input('Qual informação deseja alterar? ').capitalize()
    
    if info_produto not in produto_encontrado or info_produto == 'Código':
        print('ERRO: Informação inválida!')
        return

    nova_info = input(f'Digite o novo valor para {info_produto}: ')
    
    # Validação de acordo com o tipo de informação
    if info_produto == 'Preço':
        try:
            nova_info = float(nova_info)
            if nova_info < 0:
                print('ERRO: Preço não pode ser negativo!')
                return
        except ValueError:
            print('ERRO: Preço inválido!')
            return
            
    elif info_produto == 'Quantidade':
        try:
            nova_info = int(nova_info)
            if nova_info < 0:
                print('ERRO: Quantidade não pode ser negativa!')
                return
        except ValueError:
            print('ERRO: Quantidade inválida!')
            return
            
    elif info_produto == 'Categoria':
        nova_info = nova_info.capitalize()
        if nova_info not in categorias:
            print('ERRO: Categoria inválida!')
            return

    produto_encontrado[info_produto] = nova_info
    print('SUCESSO: Informação alterada com sucesso!')

# Função para excluir um produto
def excluir_produto():
    try:
        codigo = int(input('\nDigite o código do produto que deseja excluir: '))
    except ValueError:
        print('ERRO: Código inválido!')
        return

    produto_excluido = None
    for p in produtos_lista:
        if p['Código'] == codigo:
            produto_excluido = p
            break
    
    if produto_excluido:
        confirmacao = input(f'Tem certeza que deseja excluir "{produto_excluido["Nome"]}"? (S/N): ').upper()
        
        if confirmacao == 'S':
            produtos_lista.remove(produto_excluido)
            codigos.remove(codigo)
            print('SUCESSO: Produto excluído com sucesso!')
        else:
            print('Exclusão cancelada.')
    else:
        print('ERRO: Produto não encontrado.')

# Função para gerar relatório por categoria
def relatorio_categoria():
    if not produtos_lista:
        print('\nNenhum produto cadastrado.')
        return
    
    print('\n--- RELATÓRIO POR CATEGORIA ---')
    
    for cat in categorias:
        produtos_categoria = [p for p in produtos_lista if p['Categoria'] == cat]
        
        if produtos_categoria:
            print(f'\nCategoria: {cat}')
            print(f'   Quantidade de produtos: {len(produtos_categoria)}')
            
            for p in produtos_categoria:
                print(f'   - {p["Nome"]} | Estoque: {p["Quantidade"]} | Preço: R$ {p["Preço"]:.2f}')

# Função para mostrar produtos com estoque baixo
def estoque_baixo():
    try:
        limite = int(input('\nDigite o limite de estoque considerado baixo: '))
    except ValueError:
        print('ERRO: Valor inválido!')
        return
    
    produtos_baixo = [p for p in produtos_lista if p['Quantidade'] <= limite]
    
    if not produtos_baixo:
        print(f'\nNenhum produto com estoque abaixo de {limite} unidades.')
        return
    
    print(f'\nALERTA: PRODUTOS COM ESTOQUE BAIXO (<= {limite} unidades):')
    print('-' * 60)
    
    for p in produtos_baixo:
        print(f"{p['Nome']:<25} | Estoque: {p['Quantidade']:<5} | Código: {p['Código']}")

# Função para calcular valor total do estoque
def valor_total_estoque():
    if not produtos_lista:
        print('\nNenhum produto cadastrado.')
        return
    
    total = sum(p['Preço'] * p['Quantidade'] for p in produtos_lista)
    
    print('\n--- VALOR TOTAL DO ESTOQUE ---')
    print(f'Valor total: R$ {total:.2f}')
    print(f'Quantidade de produtos diferentes: {len(produtos_lista)}')
    print(f'Valor médio por produto: R$ {total / len(produtos_lista):.2f}')

# Programa principal
def main():
    print('Bem-vindo ao Sistema de Gestão de Produtos!')
    
    while True:
        limpar_tela()
        exibir_menu()
        
        try:
            opcao = int(input('\nDigite sua opção: '))
        except ValueError:
            print('ERRO: Entrada inválida! Digite apenas números.')
            input('Pressione ENTER para continuar...')
            continue

        if opcao == 1:
            cadastrar_produto()
        elif opcao == 2:
            listar_produtos()
        elif opcao == 3:
            buscar_produto()
        elif opcao == 4:
            atualizar_produto()
        elif opcao == 5:
            excluir_produto()
        elif opcao == 6:
            relatorio_categoria()
        elif opcao == 7:
            estoque_baixo()
        elif opcao == 8:
            valor_total_estoque()
        elif opcao == 0:
            print('\nSistema encerrado. Até logo!')
            break
        else:
            print('ERRO: Opção inválida! Escolha uma opção do menu.')
        
        input('\nPressione ENTER para continuar...')

# Execução do programa
if __name__ == '__main__':
    main()