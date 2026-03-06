import tkinter as tk
from tkinter import messagebox, ttk

import matplotlib.pyplot as plt


class FinanceiroApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Controle Financeiro")
        self.root.geometry("640x520")

        self.gastos = {}

        self._build_ui()

    def _build_ui(self) -> None:
        frame = ttk.Frame(self.root, padding=16)
        frame.pack(fill="both", expand=True)

        ttk.Label(frame, text="Valor recebido (R$):").grid(row=0, column=0, sticky="w")
        self.valor_recebido_entry = ttk.Entry(frame, width=20)
        self.valor_recebido_entry.grid(row=0, column=1, sticky="w", pady=(0, 8))

        ttk.Separator(frame).grid(row=1, column=0, columnspan=3, sticky="ew", pady=8)

        ttk.Label(frame, text="Categoria:").grid(row=2, column=0, sticky="w")
        self.categoria_entry = ttk.Entry(frame, width=25)
        self.categoria_entry.grid(row=2, column=1, sticky="w")

        ttk.Label(frame, text="Valor gasto (R$):").grid(row=3, column=0, sticky="w", pady=(8, 0))
        self.valor_gasto_entry = ttk.Entry(frame, width=20)
        self.valor_gasto_entry.grid(row=3, column=1, sticky="w", pady=(8, 0))

        ttk.Button(frame, text="Adicionar gasto", command=self.adicionar_gasto).grid(
            row=4, column=0, columnspan=2, sticky="w", pady=10
        )

        self.lista_gastos = tk.Listbox(frame, height=10, width=60)
        self.lista_gastos.grid(row=5, column=0, columnspan=3, sticky="ew", pady=8)

        botoes = ttk.Frame(frame)
        botoes.grid(row=6, column=0, columnspan=3, sticky="w", pady=8)
        ttk.Button(botoes, text="Gerar resumo e grafico", command=self.gerar_resultado).pack(
            side="left", padx=(0, 8)
        )
        ttk.Button(botoes, text="Limpar", command=self.limpar_tudo).pack(side="left")

        self.resumo_label = ttk.Label(frame, text="", justify="left")
        self.resumo_label.grid(row=7, column=0, columnspan=3, sticky="w", pady=(8, 0))

        frame.columnconfigure(2, weight=1)

    def adicionar_gasto(self) -> None:
        categoria = self.categoria_entry.get().strip()
        valor_str = self.valor_gasto_entry.get().strip().replace(",", ".")

        if not categoria:
            messagebox.showerror("Erro", "Informe uma categoria.")
            return

        try:
            valor = float(valor_str)
            if valor < 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Erro", "Informe um valor de gasto valido.")
            return

        self.gastos[categoria] = self.gastos.get(categoria, 0.0) + valor
        self._atualizar_lista()

        self.categoria_entry.delete(0, tk.END)
        self.valor_gasto_entry.delete(0, tk.END)
        self.categoria_entry.focus()

    def gerar_resultado(self) -> None:
        valor_recebido_str = self.valor_recebido_entry.get().strip().replace(",", ".")

        try:
            valor_recebido = float(valor_recebido_str)
            if valor_recebido <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Erro", "Informe um valor recebido valido e maior que zero.")
            return

        total_gasto = sum(self.gastos.values())
        saldo = valor_recebido - total_gasto

        percentual_total = (total_gasto / valor_recebido) * 100
        resumo = (
            f"Valor Recebido: R$ {valor_recebido:.2f}\n"
            f"Total Gasto: R$ {total_gasto:.2f} ({percentual_total:.1f}%)\n"
            f"Saldo: R$ {saldo:.2f}"
        )
        self.resumo_label.config(text=resumo)

        labels = list(self.gastos.keys()) + ["Saldo"]
        valores = list(self.gastos.values()) + [max(saldo, 0)]
        cores = plt.cm.Set3(range(len(labels)))

        plt.figure(figsize=(10, 7))
        plt.pie(valores, labels=labels, autopct="%1.1f%%", colors=cores, startangle=90)
        plt.title(
            "Distribuicao de Gastos\n"
            f"Valor Recebido: R$ {valor_recebido:.2f} | Total Gasto: R$ {total_gasto:.2f}"
        )
        plt.axis("equal")
        plt.tight_layout()
        plt.show()

    def limpar_tudo(self) -> None:
        self.gastos.clear()
        self.valor_recebido_entry.delete(0, tk.END)
        self.categoria_entry.delete(0, tk.END)
        self.valor_gasto_entry.delete(0, tk.END)
        self.lista_gastos.delete(0, tk.END)
        self.resumo_label.config(text="")

    def _atualizar_lista(self) -> None:
        self.lista_gastos.delete(0, tk.END)
        for categoria, valor in sorted(self.gastos.items()):
            self.lista_gastos.insert(tk.END, f"{categoria}: R$ {valor:.2f}")


def main() -> None:
    root = tk.Tk()
    FinanceiroApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
