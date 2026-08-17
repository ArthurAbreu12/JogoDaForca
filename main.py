import random
import tkinter as tk
from tkinter import messagebox


# Lista de palavras disponíveis
PALAVRAS = [
    "python",
    "computador",
    "hardware",
    "software",
    "internet",
    "mouse",
    "teclado",
    "hacker",
    "java",
    "javascript",
    "web",
    "inteligenciaartificial"
]


# Desenhos da forca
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
   /|   |
        |
        |
    =========
    """,
    """
    +---+
    |   |
    O   |
   /|\\  |
        |
        |
    =========
    """,
    """
    +---+
    |   |
    O   |
   /|\\  |
   /    |
        |
    =========
    """,
    """
    +---+
    |   |
    O   |
   /|\\  |
   / \\  |
        |
    =========
    """
]


class JogoDaForca:
    def __init__(self, root):
        self.root = root

        self.root.title("Jogo da Forca")
        self.root.geometry("600x650")
        self.root.resizable(False, False)

        self.root.configure(bg="#1e1e1e")

        self.iniciar_jogo()
        self.criar_interface()
        self.atualizar_interface()

    def iniciar_jogo(self):
        """Inicia ou reinicia o jogo."""

        self.palavra = random.choice(PALAVRAS)
        self.tentativas = 6
        self.erros = 0
        self.letras_descobertas = ["_"] * len(self.palavra)
        self.letras_usadas = []

    def criar_interface(self):
        """Cria os elementos da interface."""

        titulo = tk.Label(
            self.root,
            text="🎮 JOGO DA FORCA",
            font=("Arial", 26, "bold"),
            bg="#1e1e1e",
            fg="white"
        )
        titulo.pack(pady=20)

        self.forca_label = tk.Label(
            self.root,
            text="",
            font=("Courier New", 14),
            justify="left",
            bg="#1e1e1e",
            fg="white"
        )
        self.forca_label.pack()

        self.palavra_label = tk.Label(
            self.root,
            text="",
            font=("Arial", 26, "bold"),
            bg="#1e1e1e",
            fg="#00ff88"
        )
        self.palavra_label.pack(pady=20)

        self.tentativas_label = tk.Label(
            self.root,
            text="",
            font=("Arial", 14),
            bg="#1e1e1e",
            fg="white"
        )
        self.tentativas_label.pack()

        self.letras_label = tk.Label(
            self.root,
            text="",
            font=("Arial", 13),
            bg="#1e1e1e",
            fg="#cccccc"
        )
        self.letras_label.pack(pady=10)

        instrucoes = tk.Label(
            self.root,
            text="Digite uma letra:",
            font=("Arial", 14),
            bg="#1e1e1e",
            fg="white"
        )
        instrucoes.pack(pady=(20, 5))

        entrada_frame = tk.Frame(
            self.root,
            bg="#1e1e1e"
        )
        entrada_frame.pack()

        self.letra_entry = tk.Entry(
            entrada_frame,
            font=("Arial", 20),
            width=5,
            justify="center"
        )
        self.letra_entry.pack(side="left", padx=5)

        self.tentar_button = tk.Button(
            entrada_frame,
            text="Tentar",
            font=("Arial", 13, "bold"),
            command=self.verificar_letra,
            bg="#00aa66",
            fg="white",
            activebackground="#008f55",
            activeforeground="white",
            width=10
        )
        self.tentar_button.pack(side="left", padx=5)

        self.novo_jogo_button = tk.Button(
            self.root,
            text="Novo Jogo",
            font=("Arial", 13, "bold"),
            command=self.novo_jogo,
            bg="#444444",
            fg="white",
            activebackground="#555555",
            activeforeground="white",
            width=15
        )
        self.novo_jogo_button.pack(pady=25)

        self.letra_entry.bind("<Return>", lambda event: self.verificar_letra())

        self.letra_entry.focus()

    def atualizar_interface(self):
        """Atualiza as informações mostradas na tela."""

        self.forca_label.config(text=FORCA[self.erros])

        self.palavra_label.config(
            text=" ".join(self.letras_descobertas)
        )

        self.tentativas_label.config(
            text=f"Tentativas restantes: {self.tentativas}"
        )

        if self.letras_usadas:
            letras = ", ".join(self.letras_usadas)
        else:
            letras = "Nenhuma"

        self.letras_label.config(
            text=f"Letras usadas: {letras}"
        )

    def verificar_letra(self):
        """Verifica a letra digitada pelo jogador."""

        letra = self.letra_entry.get().lower().strip()

        self.letra_entry.delete(0, tk.END)

        # Verifica se foi digitada apenas uma letra
        if len(letra) != 1 or not letra.isalpha():
            messagebox.showwarning(
                "Entrada inválida",
                "Digite apenas uma letra."
            )
            return

        # Verifica se a letra já foi usada
        if letra in self.letras_usadas:
            messagebox.showwarning(
                "Letra repetida",
                "Você já utilizou essa letra."
            )
            return

        self.letras_usadas.append(letra)

        # Se acertou
        if letra in self.palavra:

            for i in range(len(self.palavra)):
                if self.palavra[i] == letra:
                    self.letras_descobertas[i] = letra

            self.atualizar_interface()

            # Verifica vitória
            if "_" not in self.letras_descobertas:
                self.finalizar_vitoria()

        # Se errou
        else:
            self.tentativas -= 1
            self.erros += 1

            self.atualizar_interface()

            # Verifica derrota
            if self.tentativas == 0:
                self.finalizar_derrota()

    def finalizar_vitoria(self):
        """Finaliza o jogo quando o jogador vence."""

        self.tentar_button.config(state="disabled")
        self.letra_entry.config(state="disabled")

        messagebox.showinfo(
            "🎉 Você venceu!",
            f"Parabéns!\n\n"
            f"Você descobriu a palavra:\n"
            f"{self.palavra.upper()}"
        )

    def finalizar_derrota(self):
        """Finaliza o jogo quando o jogador perde."""

        self.forca_label.config(text=FORCA[6])

        self.tentar_button.config(state="disabled")
        self.letra_entry.config(state="disabled")

        messagebox.showerror(
            "💀 Game Over!",
            f"Você perdeu!\n\n"
            f"A palavra era:\n"
            f"{self.palavra.upper()}"
        )

    def novo_jogo(self):
        """Começa uma nova partida."""

        self.iniciar_jogo()

        self.tentar_button.config(state="normal")
        self.letra_entry.config(state="normal")

        self.atualizar_interface()

        self.letra_entry.focus()


# Inicialização do aplicativo
if __name__ == "__main__":
    root = tk.Tk()

    jogo = JogoDaForca(root)

    root.mainloop()