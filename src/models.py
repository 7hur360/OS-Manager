# src/models.py
from __future__ import annotations
from dataclasses import dataclass, field

SITUACOES = ("Pendente", "Em andamento", "Concluído", "Entregue")


@dataclass
# O decorador @dataclass (do módulo dataclasses) gera automaticamente métodos comuns para classes que servem principalmente para guardar dados — como __init__, __repr__ e __eq__ —, eliminando código repetitivo.

# __init__: cria o construtor na ordem dos atributos declarados.
# __repr__: formata a impressão do objeto de forma legível para debug.
# __eq__: compara dois objetos pelo conteúdo dos atributos (e não só pela identidade na memória).

class OrdemServico:
    numero: int
    titulo: str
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

    def exibir_informacoes(self) -> dict:
        return {
            "numero": self.numero,
            "titulo": self.titulo,  # <-- ADICIONAR AQUI
            "cliente": self.cliente,
            # ... resto
        }

    def linha_tabela(self) -> str:
        # Pode incluir o título na listagem se quiser
        return (
            f"{self.numero:03d}  | {self.titulo[:15]:<15} | {self.cliente[:18]:<18} | "
            f"{self.equipamento[:12]:<12} | {self.situacao:<13} | "
            f"R$ {self.valor:>8.2f}"
        )
