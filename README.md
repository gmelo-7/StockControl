# StockControl – Sistema de Gerenciamento de Estoque

## Sobre o projeto

O **StockControl** é um sistema de gerenciamento de estoque desenvolvido em Python, como parte do Projeto Integrador do curso de Engenharia de Software.

O objetivo do sistema é facilitar o controle de produtos, permitindo registrar informações, acompanhar movimentações de estoque e identificar produtos com quantidades reduzidas.

A aplicação funciona por meio de um menu interativo no terminal e utiliza arquivos JSON para armazenar os dados, permitindo que as informações permaneçam salvas mesmo após o encerramento do programa.

## Funcionalidades

- **Cadastrar produtos:** registra novos produtos com identificação, nome, categoria, quantidade e preço.
- **Consultar produtos:** permite visualizar os produtos cadastrados.
- **Atualizar produtos:** possibilita modificar as informações dos produtos.
- **Excluir produtos:** permite remover produtos do cadastro.
- **Entrada de estoque:** registra o aumento da quantidade de produtos.
- **Saída de estoque:** registra a retirada de produtos, impedindo saídas superiores à quantidade disponível.
- **Relatório de estoque baixo:** identifica produtos com quantidade igual ou inferior ao limite definido de 5 unidades.
- **Armazenamento de dados:** salva as informações em arquivo JSON.

## Tecnologias utilizadas

- **Python 3.9 ou superior:** linguagem de programação utilizada no desenvolvimento.
- **JSON:** formato utilizado para armazenamento persistente dos dados.
- **Bibliotecas padrão do Python:** recursos nativos da linguagem, sem necessidade de instalar dependências externas.

## Como executar o projeto

### 1. Pré-requisitos

Ter o Python 3.9 ou superior instalado no computador.

### 2. Clonar o repositório

```bash
git clone https://github.com/gmelo-7/StockControl.git
```

### 3. Acessar a pasta do projeto

```bash
cd StockControl
```

### 4. Executar o programa

```bash
python3 sistema_gerenciamento_estoque.py
```

No Windows, também pode ser utilizado:

```bash
python sistema_gerenciamento_estoque.py
```

Após a execução, o menu interativo será apresentado no terminal.

## Armazenamento dos dados

O sistema utiliza o arquivo `estoque.json` para armazenar os dados dos produtos cadastrados.

As informações são salvas automaticamente, permitindo que os registros sejam recuperados quando o programa for executado novamente.

## Estrutura do repositório

```text
StockControl/
│
├── sistema_gerenciamento_estoque.py
├── estoque.json
├── Projeto_Integrador_Completo_Guilherme_Melo_Gomes.zip
└── README.md
```

**Observação:** o arquivo `estoque.json` é criado pelo sistema durante sua utilização.

## Objetivo acadêmico

Este projeto foi desenvolvido com a finalidade de aplicar conhecimentos de lógica de programação, estruturas de dados, funções, validação de entradas, manipulação de arquivos e persistência de informações.

A implementação busca demonstrar, na prática, como a linguagem Python pode ser utilizada para desenvolver uma solução funcional para o gerenciamento de estoque.

## Autor

**Guilherme Melo Gomes**

Curso: Engenharia de Software

Instituição: UNISA – Universidade Santo Amaro

## Repositório

[https://github.com/gmelo-7/StockControl](https://github.com/gmelo-7/StockControl)
