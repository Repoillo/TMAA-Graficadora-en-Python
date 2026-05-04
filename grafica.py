import customtkinter as ctk
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from tkinter import messagebox

ctk.set_appearance_mode("Light")

class AppGraficadora(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        self.title("Graficadora de Funciones Lineales")
        self.geometry("700x600")
        self.minsize(600, 500)
        self.configure(fg_color="#ffffff")
        
        self.canvas_grafica = None
        
        self.crear_interfaz()

    def crear_interfaz(self):
        self.frame_controles = ctk.CTkFrame(self, fg_color="#ffffff")
        self.frame_controles.pack(pady=20, padx=20, fill="x")
        
        ctk.CTkLabel(self.frame_controles, text="Función: f(x) = mx + b", font=("Roboto", 20, "bold"), text_color="black").pack(pady=10)
        
        frame_inputs = ctk.CTkFrame(self.frame_controles, fg_color="transparent")
        frame_inputs.pack(pady=10)
        
        ctk.CTkLabel(frame_inputs, text="Pendiente (m):", font=("Roboto", 14), text_color="black").grid(row=0, column=0, padx=10)
        self.entry_m = ctk.CTkEntry(frame_inputs, width=80, fg_color="#ffffff", text_color="black", border_color="#1b5e20")
        self.entry_m.grid(row=0, column=1, padx=10)
        
        ctk.CTkLabel(frame_inputs, text="Intersección (b):", font=("Roboto", 14), text_color="black").grid(row=0, column=2, padx=10)
        self.entry_b = ctk.CTkEntry(frame_inputs, width=80, fg_color="#ffffff", text_color="black", border_color="#1b5e20")
        self.entry_b.grid(row=0, column=3, padx=10)
        
        self.btn_graficar = ctk.CTkButton(self.frame_controles, text="Graficar", fg_color="#1b5e20", hover_color="#003300", command=self.validar_y_graficar)
        self.btn_graficar.pack(pady=15)
        
        self.frame_grafica = ctk.CTkFrame(self, fg_color="#ffffff")
        self.frame_grafica.pack(pady=10, padx=20, fill="both", expand=True)

    def validar_y_graficar(self):
        valor_m = self.entry_m.get().strip()
        valor_b = self.entry_b.get().strip()
        
        if not valor_m or not valor_b:
            messagebox.showwarning("Faltan datos", "Por favor ingresa valores para 'm' y 'b'.")
            return
            
        try:
            m = float(valor_m)
            b = float(valor_b)
        except ValueError:
            messagebox.showerror("Datos inválidos", "Ingresa solo números válidos.")
            return

        if abs(m) > 1000 or abs(b) > 1000:
            messagebox.showwarning("Límite excedido", "Para mantener la integridad de la gráfica, usa valores entre -1000 y 1000.")
            return

        self.dibujar_grafica(m, b)

    def dibujar_grafica(self, m, b):
        if self.canvas_grafica:
            self.canvas_grafica.get_tk_widget().destroy()
            
        x = np.linspace(-10, 10, 100)
        y = (m * x) + b
        
        fig, ax = plt.subplots(figsize=(6, 4), dpi=100)
        
        fig.patch.set_facecolor('#ffffff')
        ax.set_facecolor('#ffffff')
        ax.tick_params(colors='black')
        for spine in ax.spines.values():
            spine.set_edgecolor('black')
            
        ax.plot(x, y, color='#1b5e20', linewidth=2, label=f'f(x) = {m}x + {b}')
        
        ax.axhline(0, color='black', linewidth=1.5)
        ax.axvline(0, color='black', linewidth=1.5)
        ax.grid(color='gray', linestyle='--', linewidth=0.5, alpha=0.5)
        
        ax.set_title("Gráfica de Función Lineal", color='black', pad=10)
        ax.set_xlabel("Eje X", color='black')
        ax.set_ylabel("Eje Y", color='black')
        ax.legend(loc='upper left')

        self.canvas_grafica = FigureCanvasTkAgg(fig, master=self.frame_grafica)
        self.canvas_grafica.draw()
        self.canvas_grafica.get_tk_widget().pack(fill="both", expand=True, padx=10, pady=10)

if __name__ == "__main__":
    app = AppGraficadora()
    app.mainloop()