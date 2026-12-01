#!/usr/bin/env python3
"""
Sistema de Gerenciamento de Estoque e Controle de Produtos
Projeto Integrador - Laboratório de Programação
Autor: Guilherme Melo Gomes
RA: 5825008

Requisitos: Python 3.9 ou superior. Não exige bibliotecas externas.
Execução: python sistema_gerenciamento_estoque.py
Os dados são armazenados em estoque.json na mesma pasta do programa.
"""
import json
from pathlib import Path

ARQUIVO_DADOS = Path(__file__).with_name("estoque.json")
LIMITE_ESTOQUE_BAIXO = 5


def carregar_produtos():
    """Carrega os produtos salvos; retorna lista vazia se ainda não houver arquivo."""
    if not ARQUIVO_DADOS.exists():
        return []
    try:
        with ARQUIVO_DADOS.open("r", encoding="utf-8") as arquivo:
            dados = json.load(arquivo)
        if not isinstance(dados, list):
            raise ValueError("Formato de dados inválido.")
        return dados
    except (json.JSONDecodeError, OSError, ValueError) as erro:
        print(f"Aviso: não foi possível carregar os dados: {erro}")
        return []


def salvar_produtos(produtos):
    """Persiste a lista de produtos em formato JSON."""
    temporario = ARQUIVO_DADOS.with_suffix(".tmp")
    with temporario.open("w", encoding="utf-8") as arquivo:
        json.dump(produtos, arquivo, ensure_ascii=False, indent=4)
    temporario.replace(ARQUIVO_DADOS)


def ler_texto(mensagem):
    while True:
        valor = input(mensagem).strip()
        if valor:
            return valor
        print("O campo não pode ficar vazio.")


def ler_inteiro(mensagem, minimo=0):
    while True:
        try:
            valor = int(input(mensagem))
            if valor < minimo:
                print(f"Informe um número maior ou igual a {minimo}.")
                continue
            return valor
        except ValueError:
            print("Entrada inválida. Digite um número inteiro.")


def ler_preco(mensagem):
    while True:
        entrada = input(mensagem).strip().replace(",", ".")
        try:
            valor = float(entrada)
            if valor < 0:
                print("O preço não pode ser negativo.")
                continue
            return round(valor, 2)
        except ValueError:
            print("Preço inválido. Exemplo: 12.50")


def proximo_id(produtos):
    return max((p["id"] for p in produtos), default=0) + 1


def cadastrar_produto(produtos):
    print("\n--- Cadastro de produto ---")
    nome = ler_texto("Nome: ")
    categoria = ler_texto("Categoria: ")
    quantidade = ler_inteiro("Quantidade inicial: ")
    preco = ler_preco("Preço unitário (R$): ")
    produto = {
        "id": proximo_id(produtos),
        "nome": nome,
        "categoria": categoria,
        "quantidade": quantidade,
        "preco": preco
    }
    produtos.append(produto)
    salvar_produtos(produtos)
    print(f"Produto cadastrado com ID {produto['id']}.")


def listar_produtos(produtos):
    print("\n--- Produtos cadastrados ---")
    if not produtos:
        print("Nenhum produto cadastrado.")
        return
    print(f"{'ID':<5} {'NOME':<24} {'CATEGORIA':<18} {'QTD.':>6} {'PREÇO':>12}")
    print("-" * 70)
    for p in produtos:
        print(f"{p['id']:<5} {p['nome'][:23]:<24} {p['categoria'][:17]:<18} "
              f"{p['quantidade']:>6} R$ {p['preco']:>8.2f}")


def buscar_por_id(produtos, identificador):
    return next((p for p in produtos if p["id"] == identificador), None)


def consultar_produto(produtos):
    identificador = ler_inteiro("Informe o ID do produto: ", minimo=1)
    produto = buscar_por_id(produtos, identificador)
    if produto is None:
        print("Produto não encontrado.")
        return
    print("\nDados do produto")
    for chave, valor in produto.items():
        if chave == "preco":
            print(f"Preço: R$ {valor:.2f}")
        else:
            print(f"{chave.capitalize()}: {valor}")


def alterar_produto(produtos):
    identificador = ler_inteiro("ID do produto que deseja alterar: ", minimo=1)
    produto = buscar_por_id(produtos, identificador)
    if produto is None:
        print("Produto não encontrado.")
        return
    print("Pressione Enter para manter o valor atual.")
    nome = input(f"Nome [{produto['nome']}]: ").strip()
    categoria = input(f"Categoria [{produto['categoria']}]: ").strip()
    if nome:
        produto["nome"] = nome
    if categoria:
        produto["categoria"] = categoria
    nova_quantidade = input(f"Quantidade [{produto['quantidade']}]: ").strip()
    if nova_quantidade:
        try:
            valor = int(nova_quantidade)
            if valor < 0:
                raise ValueError
            produto["quantidade"] = valor
        except ValueError:
            print("Quantidade inválida; valor anterior mantido.")
    novo_preco = input(f"Preço [{produto['preco']:.2f}]: ").strip()
    if novo_preco:
        try:
            valor = float(novo_preco.replace(",", "."))
            if valor < 0:
                raise ValueError
            produto["preco"] = round(valor, 2)
        except ValueError:
            print("Preço inválido; valor anterior mantido.")
    salvar_produtos(produtos)
    print("Produto atualizado.")


def excluir_produto(produtos):
    identificador = ler_inteiro("ID do produto que deseja excluir: ", minimo=1)
    produto = buscar_por_id(produtos, identificador)
    if produto is None:
        print("Produto não encontrado.")
        return
    confirmacao = input(f"Confirma a exclusão de '{produto['nome']}'? (s/n): ").strip().lower()
    if confirmacao == "s":
        produtos.remove(produto)
        salvar_produtos(produtos)
        print("Produto excluído.")
    else:
        print("Exclusão cancelada.")


def registrar_movimentacao(produtos):
    identificador = ler_inteiro("ID do produto: ", minimo=1)
    produto = buscar_por_id(produtos, identificador)
    if produto is None:
        print("Produto não encontrado.")
        return
    print("1 - Entrada de unidades")
    print("2 - Saída de unidades")
    opcao = input("Tipo de movimentação: ").strip()
    quantidade = ler_inteiro("Quantidade movimentada: ", minimo=1)
    if opcao == "1":
        produto["quantidade"] += quantidade
    elif opcao == "2":
        if quantidade > produto["quantidade"]:
            print("Operação não realizada: estoque insuficiente.")
            return
        produto["quantidade"] -= quantidade
    else:
        print("Opção inválida.")
        return
    salvar_produtos(produtos)
    print(f"Movimentação registrada. Saldo atual: {produto['quantidade']} unidade(s).")


def relatorio_estoque_baixo(produtos):
    baixos = [p for p in produtos if p["quantidade"] <= LIMITE_ESTOQUE_BAIXO]
    print(f"\n--- Estoque baixo (limite: {LIMITE_ESTOQUE_BAIXO}) ---")
    if not baixos:
        print("Nenhum produto está no limite de estoque baixo.")
        return
    for p in baixos:
        print(f"ID {p['id']} - {p['nome']}: {p['quantidade']} unidade(s)")


def exibir_menu():
    print("""
========== SISTEMA DE ESTOQUE ==========
1 - Cadastrar produto
2 - Listar produtos
3 - Consultar produto
4 - Alterar produto
5 - Excluir produto
6 - Registrar entrada/saída
7 - Relatório de estoque baixo
0 - Sair
========================================
""")


def executar():
    produtos = carregar_produtos()
    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ").strip()
        if opcao == "1":
            cadastrar_produto(produtos)
        elif opcao == "2":
            listar_produtos(produtos)
        elif opcao == "3":
            consultar_produto(produtos)
        elif opcao == "4":
            alterar_produto(produtos)
        elif opcao == "5":
            excluir_produto(produtos)
        elif opcao == "6":
            registrar_movimentacao(produtos)
        elif opcao == "7":
            relatorio_estoque_baixo(produtos)
        elif opcao == "0":
            print("Sistema encerrado.")
            break
        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    executar()
