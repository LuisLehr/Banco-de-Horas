import tkinter as tk
from tkinter import ttk, messagebox

class BancoHorasApp:
    def __init__(self, root, db_controller):
        self.root = root
        self.db = db_controller
        self.root.title("Banco de Horas")
        self.root.geometry("500x400")

        #Titulo
        ttk.Label(root, text="Banco de Horas", font=("Arial", 16, "bold")).pack(pady=20)

        # Modo 1 - Busca por Nome (Lista)
        frame_nome = ttk.LabelFrame(root, text="Busca por nome", padding=10)
        frame_nome.pack(fill="x", padx=20, pady=5)

        self.combo_nomes = ttk.Combobox(frame_nome, state="readonly", font=("Arial", 10))
        self.combo_nomes.pack(fill="x", pady=5)
        self.combo_nomes.bind("<<ComboboxSelected>>", self.ao_selecionar_nome)

        # Modo 2- Busca por cracha (digitação)
        frame_cracha = ttk.LabelFrame(root, text="Busca por número do crachá", padding=10)
        frame_cracha.pack(fill="x", padx=20, pady=5)

        self.ent_cracha = ttk.Entry(frame_cracha, font=("Arial", 10))
        self.ent_cracha.pack(side="left", padx=5, expand=True, fill="x")

        ttk.Button(frame_cracha, text="Consultar", command=self.ao_buscar_cracha).pack(side="right")

        # Área de resultado
        self.lbl_info = ttk.Label(root, text="Selecione ou digite para consultar", font=("Arial", 10), foreground="gray")
        self.lbl_info.pack(pady=(20, 0))
        
        self.lbl_resultado = ttk.Label(root, text="---:---", font=("Arial", 30, "bold"))
        self.lbl_resultado.pack(pady=10)

        #Inicializa a lista de nomes
        self.carregar_nomes()

    def carregar_nomes(self):
        nomes = self.db.listar_nomes_no_banco()
        self.combo_nomes['values'] = nomes

    def formatar_minutos(self, minutos_totais):
        """ Converte minutos para HH:MM """
        sinal = "-" if minutos_totais < 0 else ""
        minutos_abs = abs(int(minutos_totais))
        horas = minutos_abs // 60
        minutos = minutos_abs % 60
        return f"{sinal}{horas:02d}:{minutos:02d}"
    
    def exibir_saldo(self, minutos, identificador):
        tempo = self.formatar_minutos(minutos)
        cor = "green" if minutos >= 0 else "red"

        self.lbl_resultado.config(text=tempo, foreground=cor)
        self.lbl_info.config(text=f"Saldo atual para: {identificador}", foreground="black")

    def ao_selecionar_nome(self, event):
        nome = self.combo_nomes.get()
        minutos = self.db.buscar_saldo(nome, tipo="NOME")
        self.exibir_saldo(minutos, nome)
        self.ent_cracha.delete(0, tk.END) # Limpa o outro campo

    def ao_buscar_cracha(self):
        cracha = self.ent_cracha.get().strip()
        if not cracha:
            messagebox.showwarning("Aviso", "Por favor digite o número do crachá")
            return
    
        minutos = self.db.buscar_saldo(cracha, tipo="CRACHA")

        # Se retorna 0 avisa que talvez não tenha registro
        if minutos == 0:
            self.lbl_resultado.config(text="00:00", foreground="gray")
            self.lbl_info.config(text=f"Sem saldo para o crachá {cracha}, ou sem cadastro para o mesmo", foreground="orange")
        else:
            self.exibir_saldo(minutos, f"Crachá {cracha}")

        self.combo_nomes.set('') # Limpa o dropdown
