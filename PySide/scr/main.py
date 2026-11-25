# interface gráfica completa

# main.py
import tkinter as tk
from tkinter import ttk, messagebox

from src.models import OrdemServico, SITUACOES


class SistemaOS(tk.Tk):
    """Janela principal do SGAT."""

    COR_PRIMARIA   = "#0B3D91"
    COR_SECUNDARIA = "#1E88E5"
    COR_FUNDO      = "#F4F6FA"
    COR_TEXTO      = "#1A1A1A"

    def __init__(self):
        super().__init__()
        self.title("TechFix Informática — Gerenciamento de Ordens de Serviço")
        self.geometry("980x720")
        self.configure(bg=self.COR_FUNDO)

        # ---------- Estado da aplicação ---------------------------------
        self.ordens: list[OrdemServico] = []
        self.proximo_numero: int = 1     # nunca retrocede (regra de negócio)

        self._criar_widgets()
        self.atualizar_indicadores()

    # ===================================================================
    # Construção da interface
    # ===================================================================
    def _criar_widgets(self):
        # Estilos ttk
        style = ttk.Style(self)
        style.theme_use("clam")
        style.configure("Titulo.TLabel",
                        background=self.COR_PRIMARIA,
                        foreground="white",
                        font=("Segoe UI", 14, "bold"),
                        padding=10)
        style.configure("Sessao.TLabel",
                        background=self.COR_SECUNDARIA,
                        foreground="white",
                        font=("Segoe UI", 10, "bold"),
                        padding=6)
        style.configure("TButton", font=("Segoe UI", 9, "bold"), padding=6)

        # Cabeçalho
        cab = ttk.Label(self,
                        text="🛠  TECHFIX INFORMÁTICA — ORDENS DE SERVIÇO",
                        style="Titulo.TLabel", anchor="center")
        cab.pack(fill="x")

        # ---- Formulário de cadastro ------------------------------------
        frame_form = ttk.LabelFrame(self, text="  Nova Ordem de Serviço  ")
        frame_form.pack(fill="x", padx=10, pady=6)

        self.entries: dict[str, ttk.Entry] = {}
        campos = [
            ("Cliente",       "cliente"),
            ("Telefone",      "telefone"),
            ("Equipamento",   "equipamento"),
            ("Marca/Modelo",  "marca_modelo"),
            ("Valor (R$)",    "valor"),
        ]
        for i, (rotulo, chave) in enumerate(campos):
            ttk.Label(frame_form, text=rotulo + ":").grid(
                row=i, column=0, sticky="e", padx=4, pady=3)
            e = ttk.Entry(frame_form, width=40)
            e.grid(row=i, column=1, sticky="w", padx=4, pady=3)
            self.entries[chave] = e

        ttk.Label(frame_form, text="Descrição do problema:").grid(
            row=5, column=0, sticky="ne", padx=4, pady=3)
        self.txt_descricao = tk.Text(frame_form, height=3, width=42,
                                     wrap="word", font=("Segoe UI", 9))
        self.txt_descricao.grid(row=5, column=1, sticky="w", padx=4, pady=3)

        ttk.Label(frame_form, text="Situação inicial: Pendente (automático)",
                  foreground=self.COR_PRIMARIA).grid(
            row=6, column=1, sticky="w", padx=4, pady=(2, 6))

        botoes_form = ttk.Frame(frame_form)
        botoes_form.grid(row=7, column=0, columnspan=2, pady=6)
        ttk.Button(botoes_form, text="Cadastrar OS",
                   command=self.cadastrar_os).pack(side="left", padx=4)
        ttk.Button(botoes_form, text="Limpar campos",
                   command=self.limpar_form).pack(side="left", padx=4)

        # ---- Consulta ---------------------------------------------------
        frame_cons = ttk.LabelFrame(self, text="  Consulta  ")
        frame_cons.pack(fill="both", expand=False, padx=10, pady=6)

        linha_busca = ttk.Frame(frame_cons)
        linha_busca.pack(fill="x", pady=4)
        ttk.Label(linha_busca, text="Nome ou número da OS:").pack(side="left", padx=4)
        self.entry_busca = ttk.Entry(linha_busca, width=30)
        self.entry_busca.pack(side="left", padx=4)
        ttk.Button(linha_busca, text="Buscar",
                   command=self.buscar_os).pack(side="left", padx=4)
        ttk.Button(linha_busca, text="Listar todas",
                   command=self.listar_todas).pack(side="left", padx=4)

        # Área de listagem
        self.txt_lista = tk.Text(frame_cons, height=10, width=110,
                                 font=("Consolas", 10), state="disabled",
                                 bg="#FFFFFF", fg=self.COR_TEXTO)
        self.txt_lista.pack(fill="both", expand=True, padx=4, pady=4)

        # ---- Alterar situação / Remover ----------------------------------
        frame_acao = ttk.Frame(frame_cons)
        frame_acao.pack(fill="x", pady=4)
        ttk.Label(frame_acao, text="Nº OS:").pack(side="left", padx=4)
        self.entry_os_acao = ttk.Entry(frame_acao, width=8)
        self.entry_os_acao.pack(side="left", padx=4)

        ttk.Label(frame_acao, text="Nova situação:").pack(side="left", padx=(16, 4))
        self.combo_situacao = ttk.Combobox(frame_acao, values=SITUACOES,
                                           state="readonly", width=16)
        self.combo_situacao.pack(side="left", padx=4)
        ttk.Button(frame_acao, text="Alterar situação",
                   command=self.alterar_situacao).pack(side="left", padx=4)
        ttk.Button(frame_acao, text="Remover OS",
                   command=self.remover_os).pack(side="left", padx=4)

        # ---- Indicadores --------------------------------------------------
        self.lbl_indicadores = tk.Label(self, text="", justify="left",
                                        bg=self.COR_FUNDO, fg=self.COR_TEXTO,
                                        font=("Consolas", 10, "bold"))
        self.lbl_indicadores.pack(fill="x", padx=12, pady=6)

        # ---- Mensagens -----------------------------------------------------
        self.lbl_mensagem = tk.Label(self, text="Pronto para uso.",
                                     bg="#E3F2FD", fg=self.COR_PRIMARIA,
                                     anchor="w", padx=8, pady=6,
                                     font=("Segoe UI", 9, "italic"))
        self.lbl_mensagem.pack(fill="x", side="bottom")

    # ===================================================================
    # Utilidades
    # ===================================================================
    def _mensagem(self, texto: str, erro: bool = False):
        self.lbl_mensagem.config(
            text=texto,
            bg="#FFEBEE" if erro else "#E8F5E9",
            fg="#C62828" if erro else "#2E7D32")

    def _obter_valor_float(self) -> float:
        """Converte o campo valor aceitando vírgula ou ponto."""
        bruto = self.entries["valor"].get().strip().replace(",", ".")
        if not bruto:
            raise ValueError("Informe o valor do serviço.")
        try:
            valor = float(bruto)
        except ValueError:
            raise ValueError("Valor inválido. Use apenas números (ex.: 150,00).")
        if valor < 0:
            raise ValueError("O valor não pode ser negativo.")
        return valor

    def _validar_formulario(self) -> dict | None:
        """Valida e retorna os campos ou None em caso de erro."""
        dados = {k: e.get().strip() for k, e in self.entries.items()}
        dados["descricao"] = self.txt_descricao.get("1.0", "end").strip()

        vazios = [k for k, v in dados.items() if not v]
        if vazios:
            self._mensagem(f"Preencha todos os campos. Faltando: "
                           f"{', '.join(vazios)}.", erro=True)
            return None

        try:
            dados["valor"] = self._obter_valor_float()
        except ValueError as exc:
            self._mensagem(str(exc), erro=True)
            return None

        return dados

    # ===================================================================
    # RF01 – Cadastrar
    # ===================================================================
    def cadastrar_os(self):
        dados = self._validar_formulario()
        if dados is None:
            return

        try:
            ordem = OrdemServico(
                numero=self.proximo_numero,
                cliente=dados["cliente"],
                telefone=dados["telefone"],
                equipamento=dados["equipamento"],
                marca_modelo=dados["marca_modelo"],
                descricao=dados["descricao"],
                valor=dados["valor"],
            )
        except ValueError as exc:
            self._mensagem(str(exc), erro=True)
            return

        self.ordens.append(ordem)
        self.proximo_numero += 1          # número nunca é reutilizado

        self._mensagem(f"OS {ordem.numero:03d} cadastrada com sucesso!")
        self.limpar_form()
        self.listar_todas()

    # ===================================================================
    # RF06 – Limpar formulário
    # ===================================================================
    def limpar_form(self):
        for e in self.entries.values():
            e.delete(0, "end")
        self.txt_descricao.delete("1.0", "end")
        self.entries["cliente"].focus_set()

    # ===================================================================
    # RF02 / RF03 – Listar / Buscar
    # ===================================================================
    def _render_lista(self, ordens: list[OrdemServico]):
        self.txt_lista.config(state="normal")
        self.txt_lista.delete("1.0", "end")

        cabecalho = (f"{'OS':<5}| {'Cliente':<18} | {'Equipamento':<12} | "
                     f"{'Situação':<13} | {'Valor':>10}\n")
        self.txt_lista.insert("end", cabecalho)
        self.txt_lista.insert("end", "-" * 78 + "\n")

        if not ordens:
            self.txt_lista.insert("end", "Nenhuma ordem de serviço encontrada.\n")
        else:
            for os_ in ordens:
                self.txt_lista.insert("end", os_.linha_tabela() + "\n")

        self.txt_lista.config(state="disabled")

    def listar_todas(self):
        self._render_lista(self.ordens)
        self._mensagem(f"{len(self.ordens)} OS listada(s).")

    def buscar_os(self):
        termo = self.entry_busca.get().strip()
        if not termo:
            self._mensagem("Digite um nome ou número para buscar.", erro=True)
            return

        try:
            numero = int(termo)
            resultado = [o for o in self.ordens if o.numero == numero]
        except ValueError:
            resultado = [o for o in self.ordens
                         if termo.lower() in o.cliente.lower()]

        if not resultado:
            self._render_lista([])
            self._mensagem(f'Nenhum resultado para "{termo}".', erro=True)
        else:
            self._render_lista(resultado)
            self._mensagem(f"{len(resultado)} OS encontrada(s).")

    # ===================================================================
    # RF04 – Alterar situação
    # ===================================================================
    def alterar_situacao(self):
        ordem = self._localizar_por_numero()
        if ordem is None:
            return

        nova = self.combo_situacao.get()
        if not nova:
            self._mensagem("Selecione a nova situação.", erro=True)
            return
        if nova == ordem.situacao:
            self._mensagem("A situação informada é a mesma já registrada.", erro=True)
            return

        ordem.alterar_situacao(nova)
        self._mensagem(f"OS {ordem.numero:03d} → {nova}.")
        self.listar_todas()
        self.atualizar_indicadores()

    # ===================================================================
    # RF05 – Remover
    # ===================================================================
    def remover_os(self):
        ordem = self._localizar_por_numero()
        if ordem is None:
            return

        if not messagebox.askyesno("Confirmação",
                                   f"Remover a OS {ordem.numero:03d} de "
                                   f"{ordem.cliente}?"):
            return

        self.ordens.remove(ordem)
        # Observe: proximo_numero NÃO é decrementado → número não é reutilizado
        self._mensagem(f"OS {ordem.numero:03d} removida.")
        self.listar_todas()
        self.atualizar_indicadores()

    def _localizar_por_numero(self) -> OrdemServico | None:
        bruto = self.entry_os_acao.get().strip()
        if not bruto:
            self._mensagem("Informe o número da OS.", erro=True)
            return None
        try:
            numero = int(bruto)
        except ValueError:
            self._mensagem("Número da OS inválido.", erro=True)
            return None

        for o in self.ordens:
            if o.numero == numero:
                return o
        self._mensagem(f"OS {numero:03d} não encontrada.", erro=True)
        return None

    # ===================================================================
    # RF08 / RF09 – Indicadores
    # ===================================================================
    def atualizar_indicadores(self):
        total = len(self.ordens)
        pendentes   = sum(1 for o in self.ordens if o.situacao == "Pendente")
        andamento   = sum(1 for o in self.ordens if o.situacao == "Em andamento")
        concluidos  = sum(1 for o in self.ordens if o.situacao == "Concluído")
        entregues   = sum(1 for o in self.ordens if o.situacao == "Entregue")

        valor_total = sum(o.valor for o in self.ordens)
        valor_fechados = sum(o.valor for o in self.ordens
                             if o.situacao in ("Concluído", "Entregue"))

        texto = (
            f"Total: {total}   |   Pendentes: {pendentes}   |   "
            f"Em andamento: {andamento}\n"
            f"Concluídos: {concluidos}   |   Entregues: {entregues}   |   "
            f"Valor total: R$ {valor_total:,.2f}\n"
            f"Concluídos + Entregues: R$ {valor_fechados:,.2f}"
        ).replace(",", "X").replace(".", ",").replace("X", ".")

        self.lbl_indicadores.config(text=texto)


# ======================================================================
# Ponto de entrada
# ======================================================================
if __name__ == "__main__":
    app = SistemaOS()
    app.mainloop()

"""
Mapa funcionalidade > método

Requisito	            Método(s) em main.py
RF01 Cadastrar	        cadastrar_os() + _validar_formulario()
RF02 Listar	            listar_todas() + _render_lista()
RF03 Pesquisar	        buscar_os()
RF04 Alterar situação   alterar_situacao() + _localizar_por_numero()
RF05 Remover	        remover_os()
RF06 Limpar	            limpar_form()
RF07 Validar	        _validar_formulario(), _obter_valor_float(), OrdemServico.__post_init__
RF08 Indicadores	    atualizar_indicadores()
RF09 Financeiro	        dentro de atualizar_indicadores()
"""