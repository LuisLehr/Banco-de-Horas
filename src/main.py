import secrets
import tkinter as tk
from interface import BancoHorasApp
from banco_dados import BancoDados

def main():
    db = BancoDados()
    root = tk.Tk()

    # Centralizar janela
    w, h = 500, 400
    x = (root.winfo_screenwidth()// 2) - (w // 2)
    y = (root.winfo_screenheight() // 2) - (h // 2)
    root.geometry(f'{w}x{h}+{x}+{y}')

    app = BancoHorasApp(root, db)
    root.mainloop()

if __name__ == "__main__":
    main()

