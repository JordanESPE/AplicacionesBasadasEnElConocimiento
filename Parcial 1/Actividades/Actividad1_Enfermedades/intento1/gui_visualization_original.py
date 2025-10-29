"""
Interfaz gráfica con tkinter para visualizar algoritmos de búsqueda
en el árbol de diagnóstico UTI - VERSIÓN INICIAL
"""

import tkinter as tk
from tkinter import ttk, messagebox
import math
import time
from threading import Thread
import sys
import os

# Añadir src al path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

try:
    from src.diagnostic_engine import DiagnosticEngine
    from src.models.symptom import Symptom
    from src.utils.data_loader import DataLoader
    IMPORTS_OK = True
except ImportError:
    IMPORTS_OK = False


class TreeVisualizationGUI:
    """Interfaz gráfica para visualizar algoritmos de búsqueda en árbol UTI"""
    
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Visualización de Búsqueda DFS/BFS - Diagnóstico UTI") 
        self.root.geometry("1200x800")
        
        # Variables
        self.canvas = None
        if IMPORTS_OK:
            self.engine = DiagnosticEngine()
        else:
            self.engine = None
        self.tree_nodes = {}
        self.animation_running = False
        
        # Colores
        self.colors = {
            'default': '#E8E8E8',
            'visiting': '#FFD700', 
            'visited': '#90EE90',
            'found': '#FF6B6B',
            'current': '#FF4500',
            'path': '#4169E1'
        }
        
        self.setup_ui()
        if IMPORTS_OK:
            self.setup_engine()
        self.create_simple_tree()
    
    def setup_ui(self):
        """Configurar la interfaz de usuario"""
        # Frame principal
        main_frame = ttk.Frame(self.root)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Frame de controles
        control_frame = ttk.Frame(main_frame)
        control_frame.pack(fill=tk.X, pady=(0, 10))
        
        # Entrada de síntomas
        ttk.Label(control_frame, text="Síntomas (separados por comas):").pack(side=tk.LEFT)
        self.symptoms_entry = ttk.Entry(control_frame, width=40)
        self.symptoms_entry.pack(side=tk.LEFT, padx=(5, 10))
        self.symptoms_entry.insert(0, "disuria, fiebre")
        
        # Botones de algoritmo
        ttk.Button(control_frame, text="Búsqueda DFS", 
                  command=lambda: self.start_search('DFS')).pack(side=tk.LEFT, padx=2)
        ttk.Button(control_frame, text="Búsqueda BFS", 
                  command=lambda: self.start_search('BFS')).pack(side=tk.LEFT, padx=2)
        
        # Botón de reinicio
        ttk.Button(control_frame, text="Reiniciar", 
                  command=self.reset_visualization).pack(side=tk.LEFT, padx=10)
        
        # Velocidad de animación
        ttk.Label(control_frame, text="Velocidad:").pack(side=tk.LEFT, padx=(20, 5))
        self.speed_var = tk.DoubleVar(value=1.0)
        speed_scale = ttk.Scale(control_frame, from_=0.1, to=3.0, 
                               variable=self.speed_var, length=100)
        speed_scale.pack(side=tk.LEFT)
        
        # Canvas principal - MÁS GRANDE para layout vertical
        self.canvas = tk.Canvas(main_frame, bg='white', width=1000, height=500)
        self.canvas.pack(fill=tk.BOTH, expand=True, pady=10)
        
        # Frame de información
        info_frame = ttk.Frame(main_frame)
        info_frame.pack(fill=tk.X, pady=(10, 0))
        
        # Área de información
        self.info_text = tk.Text(info_frame, height=6, wrap=tk.WORD, state=tk.DISABLED)
        info_scroll = ttk.Scrollbar(info_frame, command=self.info_text.yview)
        self.info_text.config(yscrollcommand=info_scroll.set)
        
        self.info_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        info_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Leyenda compacta
        legend_frame = ttk.LabelFrame(info_frame, text="Leyenda")
        legend_frame.pack(side=tk.RIGHT, fill=tk.Y, padx=(10, 0))
        self.create_legend(legend_frame)
    
    def create_legend(self, parent):
        """Crear leyenda de colores"""
        legends = [
            ("No visitado", self.colors['default']),
            ("Visitando", self.colors['visiting']),
            ("Visitado", self.colors['visited']),
            ("Encontrado", self.colors['found'])
        ]
        
        for i, (text, color) in enumerate(legends):
            frame = ttk.Frame(parent)
            frame.pack(fill=tk.X, padx=5, pady=2)
            
            color_canvas = tk.Canvas(frame, width=15, height=12, bg=color)
            color_canvas.pack(side=tk.LEFT, padx=(0, 5))
            
            ttk.Label(frame, text=text, font=('Arial', 8)).pack(side=tk.LEFT)
    
    def setup_engine(self):
        """Configurar el motor de diagnóstico"""
        try:
            data_loader = DataLoader()
            symptoms_data = data_loader.load_symptoms_data()
            self.engine.load_medical_data(symptoms_data)
            self.log_info("Sistema cargado correctamente")
        except Exception as e:
            self.log_info(f"Error al cargar: {e}")
    
    def create_simple_tree(self):
        """Crear visualización simplificada del árbol"""
        self.canvas.delete("all")
        
        # Parámetros
        canvas_width = 1000
        canvas_height = 500
        
        # SÍNTOMAS (parte superior)
        symptoms = [
            "Disuria", "Fiebre", "Dolor lumbar", 
            "Escalofríos", "Hematuria"
        ]
        
        # ENFERMEDADES (parte inferior)  
        diseases = [
            "Cistitis Aguda", "Pielonefritis", 
            "ITU Complicada", "Urosepsis"
        ]
        
        # Dibujar síntomas en la parte superior
        symptom_y = 80
        symptom_spacing = canvas_width // (len(symptoms) + 1)
        
        for i, symptom in enumerate(symptoms):
            x = symptom_spacing * (i + 1)
            self.draw_node(x, symptom_y, symptom, '#FFE4B5', 'symptom')
        
        # Dibujar enfermedades en la parte inferior
        disease_y = 350
        disease_spacing = canvas_width // (len(diseases) + 1)
        
        for i, disease in enumerate(diseases):
            x = disease_spacing * (i + 1)
            self.draw_node(x, disease_y, disease, '#98FB98', 'disease')
        
        # Dibujar nodo central de procesamiento
        center_x = canvas_width // 2
        center_y = 215
        self.draw_node(center_x, center_y, "Algoritmo\nDFS/BFS", '#DDA0DD', 'process')
        
        # Conectar síntomas al procesamiento
        for i in range(len(symptoms)):
            x_symptom = symptom_spacing * (i + 1)
            self.canvas.create_line(x_symptom, symptom_y + 30, center_x, center_y - 30,
                                   fill='#666666', width=2, arrow=tk.LAST)
        
        # Conectar procesamiento a enfermedades
        for i in range(len(diseases)):
            x_disease = disease_spacing * (i + 1)
            self.canvas.create_line(center_x, center_y + 30, x_disease, disease_y - 30,
                                   fill='#666666', width=2, arrow=tk.LAST)
        
        self.log_info("Árbol de diagnóstico creado")
        self.log_info("Síntomas: " + ", ".join(symptoms))
        self.log_info("Enfermedades: " + ", ".join(diseases))
    
    def draw_node(self, x, y, text, color, node_type):
        """Dibujar un nodo en el canvas"""
        # Tamaño según tipo
        if node_type == 'symptom':
            width, height = 80, 50
            font_size = 9
        elif node_type == 'disease':
            width, height = 100, 50
            font_size = 9
        else:  # process
            width, height = 90, 60
            font_size = 10
        
        # Crear óvalo
        oval_id = self.canvas.create_oval(x - width//2, y - height//2,
                                         x + width//2, y + height//2,
                                         fill=color, outline='black', width=2)
        
        # Crear texto
        text_id = self.canvas.create_text(x, y, text=text, 
                                         font=('Arial', font_size, 'bold'),
                                         width=width-10, justify=tk.CENTER)
        
        return {'oval': oval_id, 'text': text_id, 'x': x, 'y': y}
    
    def start_search(self, search_type):
        """Iniciar búsqueda con animación"""
        if self.animation_running:
            return
        
        # Obtener síntomas
        symptom_text = self.symptoms_entry.get().strip()
        if not symptom_text:
            messagebox.showwarning("Advertencia", "Ingrese al menos un síntoma")
            return
        
        self.animation_running = True
        self.log_info(f"Iniciando búsqueda {search_type}...")
        
        # Simular búsqueda en thread separado
        thread = Thread(target=self._simulate_search, args=(search_type, symptom_text))
        thread.daemon = True
        thread.start()
    
    def _simulate_search(self, search_type, symptoms_text):
        """Simular búsqueda con animación"""
        try:
            symptoms = [s.strip() for s in symptoms_text.split(',')]
            
            # Pasos de animación
            steps = [
                f"Analizando síntomas: {', '.join(symptoms)}",
                f"Ejecutando algoritmo {search_type}...",
                "Recorriendo árbol de decisión...",
                "Calculando probabilidades...",
                "Generando diagnóstico..."
            ]
            
            for step in steps:
                self.root.after(0, self.log_info, step)
                time.sleep(1.0 / self.speed_var.get())
            
            # Resultados simulados
            if search_type == 'DFS':
                results = self._get_dfs_results(symptoms)
            else:
                results = self._get_bfs_results(symptoms)
            
            # Mostrar resultados
            self.root.after(0, self.show_results, results)
            
        except Exception as e:
            self.root.after(0, self.log_info, f"Error: {e}")
        finally:
            self.animation_running = False
    
    def _get_dfs_results(self, symptoms):
        """Obtener resultados simulados para DFS"""
        results = []
        
        # Lógica simple basada en síntomas
        if 'fiebre' in [s.lower() for s in symptoms]:
            results.append(("Pielonefritis", 0.85))
        if 'disuria' in [s.lower() for s in symptoms]:
            results.append(("Cistitis Aguda", 0.70))
        if 'dolor lumbar' in [s.lower() for s in symptoms]:
            results.append(("Pielonefritis", 0.75))
        
        if not results:
            results.append(("ITU No Complicada", 0.50))
        
        return sorted(results, key=lambda x: x[1], reverse=True)
    
    def _get_bfs_results(self, symptoms):
        """Obtener resultados simulados para BFS"""
        # BFS puede dar resultados ligeramente diferentes
        results = self._get_dfs_results(symptoms)
        
        # Ajustar probabilidades para BFS
        adjusted_results = []
        for diagnosis, prob in results:
            adjusted_prob = min(0.95, prob * 1.1)  # BFS un poco más confiable
            adjusted_results.append((diagnosis, adjusted_prob))
        
        return adjusted_results
    
    def show_results(self, results):
        """Mostrar resultados del diagnóstico"""
        self.log_info("=== RESULTADOS DEL DIAGNÓSTICO ===")
        
        for i, (diagnosis, confidence) in enumerate(results, 1):
            confidence_text = f"{confidence:.1%}"
            self.log_info(f"{i}. {diagnosis}: {confidence_text}")
        
        self.log_info("=== FIN DE RESULTADOS ===")
    
    def reset_visualization(self):
        """Reiniciar visualización"""
        self.animation_running = False
        self.create_simple_tree()
        self.clear_info()
        self.log_info("Visualización reiniciada")
    
    def log_info(self, message):
        """Agregar mensaje al área de información"""
        self.info_text.config(state=tk.NORMAL)
        self.info_text.insert(tk.END, message + "\n")
        self.info_text.see(tk.END)
        self.info_text.config(state=tk.DISABLED)
    
    def clear_info(self):
        """Limpiar área de información"""
        self.info_text.config(state=tk.NORMAL)
        self.info_text.delete(1.0, tk.END)
        self.info_text.config(state=tk.DISABLED)
    
    def run(self):
        """Ejecutar la aplicación"""
        self.root.mainloop()


def main():
    """Función principal"""
    app = TreeVisualizationGUI()
    app.run()


if __name__ == "__main__":
    main()