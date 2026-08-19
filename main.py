import random
import tkinter as tk
from tkinter import messagebox

PALAVRAS = [
    "python", "computador", "hardware", "software",
    "internet", "mouse", "teclado", "hacker",
    "java", "javascript", "web", "inteligenciaartificial"
]

FORCA = [
"""
+---+
|   |
    |
    |
    |
    |
=========
""",
"""
+---+
|   |
O   |
    |
    |
    |
=========
""",
"""
+---+
|   |
O   |
|   |
    |
    |
=========
""",
"""
+---+
|   |
O   |
/|  |
    |
    |
=========
""",
"""
+---+
|   |
O   |
/|\\ |
    |
    |
=========
""",
"""
+---+
|   |
O   |
/|\\ |
/    |
    |
=========
""",
"""
+---+
|   |
O   |
/|\\ |
/ \\  |
    |
=========
"""
]

class JogoDaForca:
    def __init__(self, janela):
        self.janela = janela
        janela.title("Jogo da Forca")
        janela.geometry("450x550")
        janela.resizable(False, False)

        tk.Label(
            janela, text="JOGO DA FORCA",
            font=("Arial", 24, "bold")
        ).pack(pady=15)

        self.forca = tk.Label(
            janela, font=("Courier New", 14),
            justify="left"
        )
        self.forca.pack()

        self.palavra_label = tk.Label(
            janela, font=("Arial", 24, "bold")
        )
        self.palavra_label.pack(pady=15)

        self.tentativas_label = tk.Label(
            janela, font=("Arial", 12)
        )
        self.tentativas_label.pack()

        self.letras_label = tk.Label(
            janela, font=("Arial", 11)
        )
        self.letras_label.pack(pady=10)

        self.entrada = tk.Entry(
            janela, font=("Arial", 18),
            width=5, justify="center"
        )
        self.entrada.pack()

        self.botao = tk.Button(
            janela, text="Tentar",
            width=15, command=self.verificar
        )
        self.botao.pack(pady=10)

        tk.Button(
            janela, text="Novo Jogo",
            width=15, command=self.novo_jogo
        ).pack()

        self.entrada.bind(
            "<Return>", lambda event: self.verificar()
        )

        self.novo_jogo()

    def novo_jogo(self):
        self.palavra = random.choice(PALAVRAS)
        self.tentativas = 6
        self.erros = 0
        self.descobertas = ["_"] * len(self.palavra)
        self.usadas = []

        self.botao.config(state="normal")
        self.entrada.config(state="normal")
        self.entrada.delete(0, tk.END)
        self.entrada.focus()

        self.atualizar()

    def atualizar(self):
        self.forca.config(text=FORCA[self.erros])

        self.palavra_label.config(
            text=" ".join(self.descobertas)
        )

        self.tentativas_label.config(
            text=f"Tentativas restantes: {self.tentativas}"
        )

        usadas = ", ".join(self.usadas) or "Nenhuma"
        self.letras_label.config(
            text=f"Letras usadas: {usadas}"
        )

    def verificar(self):
        letra = self.entrada.get().lower().strip()
        self.entrada.delete(0, tk.END)

        if len(letra) != 1 or not letra.isalpha():
            messagebox.showwarning(
                "Aviso",
                "Digite apenas uma letra."
            )
            return

        if letra in self.usadas:
            messagebox.showwarning(
                "Aviso",
                "Essa letra já foi usada."
            )
            return

        self.usadas.append(letra)

        if letra in self.palavra:
            for i in range(len(self.palavra)):
                if self.palavra[i] == letra:
                    self.descobertas[i] = letra

            if "_" not in self.descobertas:
                self.finalizar(
                    "Você venceu!",
                    f"A palavra era: {self.palavra.upper()}"
                )
        else:
            self.erros += 1
            self.tentativas -= 1

            if self.tentativas == 0:
                self.finalizar(
                    "Game Over!",
                    f"A palavra era: {self.palavra.upper()}"
                )

        self.atualizar()

    def finalizar(self, titulo, mensagem):
        self.atualizar()

        messagebox.showinfo(titulo, mensagem)

        self.botao.config(state="disabled")
        self.entrada.config(state="disabled")


janela = tk.Tk()
JogoDaForca(janela)
janela.mainloop()