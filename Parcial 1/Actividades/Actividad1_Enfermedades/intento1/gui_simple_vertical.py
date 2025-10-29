"""
GUI UTI SUPER SIMPLIFICADA - Solo nodos esenciales verticales
"""

import tkinter as tk
from tkinter import ttk, messagebox
import time
from threading import Thread


class SuperSimpleUTIGUI:
    """GUI Extremadamente simplificada - solo nodos esenciales"""
    
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("🏥 UTI Diagnóstico - SÚPER SIMPLIFICADO")
        self.root.geometry("800x600")
        self.root.configure(bg='#F0F8FF')
        
        self.selected_symptoms = []
        
        # Solo 4 síntomas principales
        self.symptoms = [
            "🔥 Fiebre",
            "💧 Ardor al orinar", 
            "🩸 Sangre en orina",
            "😰 Escalofríos"
        ]
        
        self.setup_simple_ui()
        self.draw_simple_tree()
    
    def setup_simple_ui(self):
        """UI súper simplificada"""
        # Header compacto
        tk.Label(self.root, 
                text="🏥 UTI - VERTICAL SIMPLIFICADO",
                font=('Arial', 14, 'bold'),
                bg='#F0F8FF').pack(pady=10)
        
        # Síntomas - una sola fila
        symptom_frame = tk.Frame(self.root, bg='#F0F8FF')
        symptom_frame.pack(pady=10)
        
        tk.Label(symptom_frame, text="Síntomas:", font=('Arial', 10, 'bold'), bg='#F0F8FF').pack()
        
        cb_frame = tk.Frame(symptom_frame, bg='#F0F8FF')
        cb_frame.pack()
        
        self.vars = {}
        for i, symptom in enumerate(self.symptoms):
            var = tk.BooleanVar()
            self.vars[i] = var
            tk.Checkbutton(cb_frame, text=symptom, variable=var, 
                          bg='#F0F8FF', command=self.update).grid(row=0, column=i, padx=10)
        
        # Botones compactos
        btn_frame = tk.Frame(self.root, bg='#F0F8FF')
        btn_frame.pack(pady=10)
        
        tk.Button(btn_frame, text="DFS", bg='#4169E1', fg='white',
                 command=lambda: self.run('DFS')).pack(side=tk.LEFT, padx=5)
        tk.Button(btn_frame, text="BFS", bg='#32CD32', fg='white',
                 command=lambda: self.run('BFS')).pack(side=tk.LEFT, padx=5)
        tk.Button(btn_frame, text="Reset", bg='#FF6347', fg='white',
                 command=self.reset).pack(side=tk.LEFT, padx=5)
        
        # Canvas MÁS PEQUEÑO pero claro
        self.canvas = tk.Canvas(self.root, bg='white', height=300, relief=tk.SUNKEN, bd=2)
        self.canvas.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        # Resultados compactos
        tk.Label(self.root, text="Resultados:", font=('Arial', 10, 'bold'), bg='#F0F8FF').pack(anchor=tk.W, padx=20)
        self.result = tk.Text(self.root, height=4, font=('Arial', 9))
        self.result.pack(fill=tk.X, padx=20, pady=5)
        
        self.result.insert(tk.END, "✅ Sistema listo - Selecciona síntomas\n")
    
    def draw_simple_tree(self):
        """Árbol SÚPER simplificado - solo 4 nodos verticales"""
        self.canvas.delete("all")
        
        w = 700
        h = 280
        x = w // 2  # Todo centrado verticalmente
        
        # 4 NIVELES VERTICALES SIMPLES
        levels = [
            (x, 40, "🏥 INICIO", '#87CEEB'),
            (x, 100, "📋 SÍNTOMAS", '#FFE4B5'),
            (x, 160, "🔍 PROCESO", '#DDA0DD'),
            (x, 220, "🏥 RESULTADO", '#98FB98')
        ]
        
        # Dibujar nodos
        for x_pos, y_pos, text, color in levels:
            # Nodo (rectángulo redondeado)
            self.canvas.create_oval(x_pos-70, y_pos-25, x_pos+70, y_pos+25,
                                   fill=color, outline='#2F4F4F', width=2)
            # Texto
            self.canvas.create_text(x_pos, y_pos, text=text, 
                                   font=('Arial', 10, 'bold'), fill='#2F4F4F')
        
        # Conexiones verticales simples
        for i in range(len(levels)-1):
            y1 = levels[i][1] + 25
            y2 = levels[i+1][1] - 25
            self.canvas.create_line(x, y1, x, y2, fill='#4682B4', width=3,
                                   arrow=tk.LAST, arrowshape=(10, 12, 5))
        
        # Actualizar síntomas si hay seleccionados
        if self.selected_symptoms:
            # Mostrar síntomas seleccionados al lado
            for i, symptom in enumerate(self.selected_symptoms[:3]):  # Max 3
                x_offset = x + 150 + (i * 20)
                self.canvas.create_oval(x_offset-40, 100-15, x_offset+40, 100+15,
                                       fill='#FFA500', outline='#2F4F4F', width=1)
                self.canvas.create_text(x_offset, 100, text=symptom.split()[1][:6], 
                                       font=('Arial', 8, 'bold'))
    
    def update(self):
        """Actualizar síntomas seleccionados"""
        self.selected_symptoms = []
        for i, var in self.vars.items():
            if var.get():
                self.selected_symptoms.append(self.symptoms[i])
        self.draw_simple_tree()
    
    def run(self, algorithm):
        """Ejecutar algoritmo súper simplificado"""
        if not self.selected_symptoms:
            messagebox.showwarning("Aviso", "Selecciona síntomas")
            return
        
        self.result.delete(1.0, tk.END)
        
        # Simulación súper simple
        Thread(target=self._simulate, args=(algorithm,), daemon=True).start()
    
    def _simulate(self, alg):
        """Simulación de algoritmo"""
        steps = [f"🔍 {alg} iniciado...", "📊 Analizando...", "✅ Completado!"]
        
        for step in steps:
            self.root.after(0, lambda s=step: self.result.insert(tk.END, s + "\n"))
            time.sleep(0.5)
        
        # Resultado simple
        if "Fiebre" in str(self.selected_symptoms):
            result = "Pielonefritis (85%)"
        elif "Ardor" in str(self.selected_symptoms):
            result = "Cistitis (70%)"
        else:
            result = "ITU Simple (50%)"
        
        final = f"\n🏥 Diagnóstico: {result}\n⚠️ Solo educativo\n"
        self.root.after(0, lambda: self.result.insert(tk.END, final))
    
    def reset(self):
        """Reset súper simple"""
        for var in self.vars.values():
            var.set(False)
        self.selected_symptoms = []
        self.result.delete(1.0, tk.END)
        self.result.insert(tk.END, "🔄 Reiniciado\n")
        self.draw_simple_tree()
    
    def run_app(self):
        self.root.mainloop()


if __name__ == "__main__":
    app = SuperSimpleUTIGUI()
    app.run_app()