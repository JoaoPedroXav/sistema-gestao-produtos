# Sistema de Gestão de Produtos

## Descrição
Sistema desenvolvido em Python para gerenciar o estoque de produtos de uma loja. Permite cadastrar, listar, buscar, atualizar e excluir produtos, além de gerar relatórios úteis para controle de estoque.

## Características
- Interface de linha de comando (CLI)
- Gerenciamento completo de produtos
- Validação de dados de entrada
- Relatórios de estoque
- Armazenamento em memória (dados não persistem após fechar o programa)

## Estrutura de Dados

### Produto
Cada produto contém as seguintes informações:
- **Código**: número inteiro único que identifica o produto
- **Nome**: nome descritivo do produto
- **Preço**: valor unitário do produto (em reais)
- **Quantidade**: quantidade disponível em estoque
- **Categoria**: classificação do produto

### Categorias Disponíveis
- Alimentos
- Limpeza
- Bebidas
- Eletrônicos
- Vestuário

## Menu Principal

```
==================================================
        SISTEMA DE GESTÃO DE PRODUTOS
==================================================
1 - Cadastrar produto
2 - Listar produtos
3 - Buscar produto
4 - Atualizar produto
5 - Excluir produto
6 - Relatório por categoria
7 - Produtos com estoque baixo
8 - Valor total do estoque
0 - Sair
==================================================
```

## Funcionalidades Detalhadas

### 1. Cadastrar Produto
Permite adicionar um novo produto ao sistema.

**Como usar:**
1. Digite `1` no menu principal
2. Informe o código do produto (deve ser único)
3. Digite o nome do produto
4. Informe o preço (aceita valores decimais)
5. Digite a quantidade em estoque
6. Escolha uma categoria da lista apresentada

**Exemplo:**
```
Digite o código do produto: 101
Digite o nome do produto: Arroz 5kg
Digite o preço do produto (R$): 25.90
Digite a quantidade em estoque: 50
Categorias disponíveis: Alimentos, Limpeza, Bebidas, Eletrônicos, Vestuário
Digite a categoria do produto: Alimentos
SUCESSO: Produto cadastrado com sucesso!
```

**Validações:**
- Código não pode ser duplicado
- Nome não pode ser vazio
- Preço e quantidade não podem ser negativos
- Categoria deve estar na lista disponível

### 2. Listar Produtos
Exibe todos os produtos cadastrados em formato de tabela.

**Como usar:**
1. Digite `2` no menu principal
2. Visualize a lista completa de produtos

**Exemplo de saída:**
```
--- LISTA DE PRODUTOS ---
------------------------------------------------------------------------------------------
Código   Nome                 Preço        Quantidade   Categoria
------------------------------------------------------------------------------------------
101      Arroz 5kg            R$ 25.90     50           Alimentos
102      Detergente           R$ 3.50      100          Limpeza
103      Refrigerante 2L      R$ 8.90      75           Bebidas
------------------------------------------------------------------------------------------
Total de produtos cadastrados: 3
```

### 3. Buscar Produto
Localiza um produto específico pelo código.

**Como usar:**
1. Digite `3` no menu principal
2. Informe o código do produto desejado
3. Visualize as informações completas

**Exemplo:**
```
Digite o código do produto: 101

Produto encontrado:
--------------------------------------------------
Código: 101
Nome: Arroz 5kg
Preço: R$ 25.90
Quantidade em estoque: 50
Categoria: Alimentos
Valor total: R$ 1295.00
--------------------------------------------------
```

**Cálculo mostrado:**
- **Valor total**: Preço × Quantidade (representa o valor daquele produto em estoque)

### 4. Atualizar Produto
Permite modificar informações de um produto existente.

**Como usar:**
1. Digite `4` no menu principal
2. Informe o código do produto
3. Escolha qual informação deseja alterar (Nome, Preço, Quantidade ou Categoria)
4. Digite o novo valor

**Exemplo:**
```
Digite o código do produto que deseja alterar: 101

Produto atual:
Nome: Arroz 5kg
Preço: R$ 25.90
Quantidade: 50
Categoria: Alimentos

Opções para alterar: Nome, Preço, Quantidade, Categoria
Qual informação deseja alterar? Preço
Digite o novo valor para Preço: 23.90
SUCESSO: Informação alterada com sucesso!
```

**Observações:**
- Não é possível alterar o código do produto
- Cada alteração mantém as validações (preço positivo, categoria válida, etc.)

### 5. Excluir Produto
Remove um produto do sistema.

**Como usar:**
1. Digite `5` no menu principal
2. Informe o código do produto
3. Confirme a exclusão digitando `S` (Sim) ou `N` (Não)

**Exemplo:**
```
Digite o código do produto que deseja excluir: 102
Tem certeza que deseja excluir "Detergente"? (S/N): S
SUCESSO: Produto excluído com sucesso!
```

**Atenção:** Esta ação não pode ser desfeita!

### 6. Relatório por Categoria
Agrupa e exibe produtos organizados por categoria.

**Como usar:**
1. Digite `6` no menu principal
2. Visualize o relatório organizado

**Exemplo de saída:**
```
--- RELATÓRIO POR CATEGORIA ---

Categoria: Alimentos
   Quantidade de produtos: 2
   - Arroz 5kg | Estoque: 50 | Preço: R$ 25.90
   - Feijão 1kg | Estoque: 80 | Preço: R$ 9.50

Categoria: Limpeza
   Quantidade de produtos: 1
   - Detergente | Estoque: 100 | Preço: R$ 3.50

Categoria: Bebidas
   Quantidade de produtos: 1
   - Refrigerante 2L | Estoque: 75 | Preço: R$ 8.90
```

**Utilidade:** Facilita visualizar quais categorias têm mais produtos cadastrados.

### 7. Produtos com Estoque Baixo
Identifica produtos que precisam reposição.

**Como usar:**
1. Digite `7` no menu principal
2. Defina o limite de estoque considerado baixo
3. Visualize os produtos abaixo desse limite

**Exemplo:**
```
Digite o limite de estoque considerado baixo: 20

ALERTA: PRODUTOS COM ESTOQUE BAIXO (<= 20 unidades):
------------------------------------------------------------
Detergente                | Estoque: 15    | Código: 102
Sabão em pó               | Estoque: 10    | Código: 105
```

**Utilidade:** Ajuda a controlar quando fazer novos pedidos de produtos.

### 8. Valor Total do Estoque
Calcula o valor financeiro total do estoque.

**Como usar:**
1. Digite `8` no menu principal
2. Visualize as estatísticas do estoque

**Exemplo de saída:**
```
--- VALOR TOTAL DO ESTOQUE ---
Valor total: R$ 5847.50
Quantidade de produtos diferentes: 8
Valor médio por produto: R$ 730.94
```

**Informações fornecidas:**
- **Valor total**: Soma de (Preço × Quantidade) de todos os produtos
- **Quantidade de produtos diferentes**: Total de produtos cadastrados
- **Valor médio por produto**: Valor total ÷ Quantidade de produtos

### 0. Sair
Encerra o sistema.

**Como usar:**
1. Digite `0` no menu principal
2. O programa será finalizado

## Mensagens do Sistema

### Mensagens de Sucesso
- `SUCESSO: Produto cadastrado com sucesso!`
- `SUCESSO: Informação alterada com sucesso!`
- `SUCESSO: Produto excluído com sucesso!`

### Mensagens de Erro
- `ERRO: Código já existente! Use outro código.`
- `ERRO: Nome não pode ser vazio!`
- `ERRO: Preço não pode ser negativo!`
- `ERRO: Quantidade não pode ser negativa!`
- `ERRO: Categoria inválida! Produto não cadastrado.`
- `ERRO: Produto não encontrado.`
- `ERRO: Código inválido! Digite apenas números.`
- `ERRO: Opção inválida! Escolha uma opção do menu.`

## Exemplo de Uso Completo

### Cenário: Cadastrando e gerenciando produtos de um mercado

```
1. Cadastrar 3 produtos:
   - Código: 1, Arroz 5kg, R$ 25.90, 50 unidades, Alimentos
   - Código: 2, Detergente, R$ 3.50, 15 unidades, Limpeza
   - Código: 3, Refrigerante 2L, R$ 8.90, 75 unidades, Bebidas

2. Listar todos os produtos (opção 2)

3. Buscar o produto código 2 (opção 3)

4. Atualizar o preço do arroz para R$ 23.90 (opção 4)

5. Verificar produtos com estoque baixo (limite 20) (opção 7)
   Resultado: Detergente aparecerá na lista

6. Ver valor total do estoque (opção 8)

7. Excluir o refrigerante (opção 5)

8. Gerar relatório por categoria (opção 6)
```

## Requisitos

- **Python 3.x**
- Não requer bibliotecas externas

## Como Executar

1. Salve o código em um arquivo chamado `sistema_produtos.py`
2. Abra o terminal/prompt de comando
3. Navegue até a pasta do arquivo
4. Execute o comando:
   ```bash
   python sistema_produtos.py
   ```

## Limitações

- Os dados não são salvos em arquivo (persistência em memória apenas)
- Ao fechar o programa, todos os dados são perdidos
- Não há função de backup ou exportação de dados
- Sistema projetado para uso local (um usuário por vez)

## Conceitos de Programação Aplicados

- **Estruturas de dados**: Listas, dicionários e conjuntos (set)
- **Estruturas de controle**: if/elif/else, while, for
- **Funções**: Modularização do código
- **Tratamento de exceções**: try/except para validação de entrada
- **List comprehension**: Para filtrar dados
- **Formatação de strings**: f-strings para saída formatada

## Melhorias Futuras

- Adicionar persistência de dados (arquivo ou banco de dados)
- Implementar filtros de busca por nome ou categoria
- Adicionar histórico de movimentações
- Criar relatórios em formato de arquivo (CSV/TXT)
- Implementar sistema de login
- Adicionar gráficos de estatísticas

## Licença

Projeto educacional de uso livre.
