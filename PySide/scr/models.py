# classe OrdemServico

# src/models.py
from __future__ import annotations
from dataclasses import dataclass, field

SITUACOES = ("Pendente", "Em andamento", "Concluído", "Entregue")


@dataclass
class OrdemServico:
    numero: int
    cliente: str
    telefone: str
    equipamento: str
    marca_modelo: str
    descricao: str
    valor: float
    situacao: str = "Pendente"

    def __post_init__(self):
        if self.situacao not in SITUACOES:
            raise ValueError(f"Situação inválida: {self.situacao}")
        if self.valor < 0:
            raise ValueError("Valor não pode ser negativo.")

    # --- Regras de negócio ---------------------------------------------
    def alterar_situacao(self, nova_situacao: str) -> None:
        if nova_situacao not in SITUACOES:
            raise ValueError(f"Situação inválida: {nova_situacao}")
        self.situacao = nova_situacao

    def exibir_informacoes(self) -> dict:
        return {
            "numero": self.numero,
            "cliente": self.cliente,
            "telefone": self.telefone,
            "equipamento": self.equipamento,
            "marca_modelo": self.marca_modelo,
            "descricao": self.descricao,
            "valor": self.valor,
            "situacao": self.situacao,
        }

    # Representação formatada para a tabela
    def linha_tabela(self) -> str:
        return (
            f"{self.numero:03d}  | {self.cliente[:18]:<18} | "
            f"{self.equipamento[:12]:<12} | {self.situacao:<13} | "
            f"R$ {self.valor:>8.2f}"
        )

"""
Por que @dataclass?
Reduz boilerplate (gera __init__, __repr__, __eq__).

"Boilerplate" em Python é um código repetitivo, padrão e estrutural que precisa ser escrito com pouca ou nenhuma alteração em vários arquivos ou projetos para que o programa funcione

-

A Programação Orientada a Objetos (POO) é um paradigma que organiza o código com base no conceito de "objetos". Em outras palavras, em uma linguagem orientada a objetos, o código é estruturado em torno de classes e objetos que representam entidades do mundo real.

Essencialmente, trata-se de uma abordagem que simplifica programas complexos ao dividi-los em unidades menores, chamadas de "objetos".

Esse paradigma foi concebido de modo que a forma como lidamos com programas reflita a maneira como interagimos com objetos no mundo real. O termo "objeto" refere-se a um conceito geral que pode representar qualquer entidade, seja ela física ou conceitual.

O paradigma orientado a objetos baseia-se, fundamentalmente, em dois conceitos-chave: classes e objetos. Todos os demais conceitos — que são igualmente importantes — são construídos a partir desses dois.

-

Código adaptado para utilizar o construtor manual tradicional (__init__), removendo o @dataclass e integrando as validações diretamente na inicialização da classe:


from __future__ import annotations

SITUACOES = ("Pendente", "Em andamento", "Concluído", "Entregue")

class OrdemServico:
    def __init__(
        self,
        numero: int,
        cliente: str,
        telefone: str,
        equipamento: str,
        marca_modelo: str,
        descricao: str,
        valor: float,
        situacao: str = "Pendente",
    ) -> None:
        if situacao not in SITUACOES:
            raise ValueError(f"Situação inválida: {situacao}")
        if valor < 0:
            raise ValueError("Valor não pode ser negativo.")

        self.numero = numero
        self.cliente = cliente
        self.telefone = telefone
        self.equipamento = equipamento
        self.marca_modelo = marca_modelo
        self.descricao = descricao
        self.valor = valor
        self.situacao = situacao

"""