"""
Interfaz gráfica con tkinter para visualizar algoritmos de búsqueda
en el árbol de diagnóstico UTI - VERSIÓN CORREGIDA DFS/BFS
"""

import tkinter as tk
from tkinter import ttk, messagebox
import math
import time
from threading import Thread
from collections import deque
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
        self.speed_var = tk.DoubleVar(value=2.0)
        speed_scale = ttk.Scale(control_frame, from_=0.5, to=5.0, 
                               variable=self.speed_var, length=120)
        speed_scale.pack(side=tk.LEFT)
        
        # Canvas principal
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
        """Crear árbol jerárquico mejorado y balanceado"""
        self.canvas.delete("all")
        self.tree_nodes.clear()
        
        canvas_width = 1000
        
        # NIVEL 1: Nodo raíz
        root_x = canvas_width // 2
        root_y = 70
        root_node = self.draw_node(root_x, root_y, "Sistema de\nDiagnóstico\nUTI", self.colors['default'], 'root')
        self.tree_nodes['root'] = root_node
        
        # NIVEL 2: Categorías
        categories = [
            (200, 180, "Síntomas\nUrinarios", self.colors['default'], 'urinary_symptoms'),
            (500, 180, "Síntomas\nSistémicos", self.colors['default'], 'systemic_symptoms'), 
            (800, 180, "Síntomas\nde Dolor", self.colors['default'], 'pain_symptoms')
        ]
        
        for x, y, text, color, key in categories:
            node = self.draw_node(x, y, text, color, 'category')
            self.tree_nodes[key] = node
            self.canvas.create_line(root_x, root_y + 50, x, y - 40,
                                   fill='#4A4A4A', width=3, smooth=True)
        
        # NIVEL 3: Síntomas
        symptoms = [
            (120, 320, "Disuria", self.colors['default'], 'disuria'),
            (280, 320, "Hematuria", self.colors['default'], 'hematuria'),
            (420, 320, "Fiebre", self.colors['default'], 'fiebre'),
            (580, 320, "Escalofríos", self.colors['default'], 'escalofríos'),
            (800, 320, "Dolor Lumbar", self.colors['default'], 'dolor_lumbar')
        ]
        
        category_to_symptoms = {
            200: [120, 280],
            500: [420, 580],
            800: [800]
        }
        
        for x, y, text, color, key in symptoms:
            node = self.draw_node(x, y, text, color, 'symptom')
            self.tree_nodes[key] = node
            
            for cat_x, symptom_xs in category_to_symptoms.items():
                if x in symptom_xs:
                    self.canvas.create_line(cat_x, 220, x, y - 30,
                                           fill='#4A4A4A', width=2, smooth=True)
        
        # NIVEL 4: Diagnósticos
        diagnoses = [
            (100, 480, "Cistitis\nAguda", self.colors['default'], 'cistitis_aguda'),
            (250, 480, "Pielonefritis", self.colors['default'], 'pielonefritis'),
            (400, 480, "Cistitis\nHemorrágica", self.colors['default'], 'cistitis_hemorrágica'),
            (550, 480, "Pielonefritis\nAguda", self.colors['default'], 'pielonefritis_aguda'),
            (700, 480, "Urosepsis", self.colors['default'], 'urosepsis')
        ]
        
        for x, y, text, color, key in diagnoses:
            node = self.draw_node(x, y, text, color, 'diagnosis')
            self.tree_nodes[key] = node
        
        # Conexiones síntoma-diagnóstico
        connections = [
            (120, 350, 100, 450, '#2E8B57'),
            (120, 350, 250, 450, '#2E8B57'),
            (280, 350, 250, 450, '#CD853F'),
            (280, 350, 400, 450, '#CD853F'),
            (420, 350, 550, 450, '#DC143C'),
            (420, 350, 700, 450, '#DC143C'),
            (580, 350, 550, 450, '#8B0000'),
            (580, 350, 700, 450, '#8B0000'),
            (800, 350, 250, 450, '#4169E1'),
            (800, 350, 550, 450, '#4169E1'),
            (800, 350, 700, 450, '#4169E1'),
        ]
        
        for x1, y1, x2, y2, color in connections:
            self.canvas.create_line(x1, y1, x2, y2,
                                   fill=color, width=2, 
                                   arrow=tk.LAST, arrowshape=(10, 12, 4),
                                   smooth=True)
        
        self.canvas.create_text(canvas_width//2, 20, 
                               text="Árbol de Diagnóstico UTI - Visualización DFS/BFS",
                               font=('Arial', 14, 'bold'), fill='#2F4F4F')
        
        self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        
        self.log_info("🌳 Árbol jerárquico UTI creado")
        self.log_info("📊 Estructura: Raíz -> 3 Categorías -> 5 Síntomas -> 5 Diagnósticos")
        self.log_info("")
        self.log_info("🔍 DFS (Depth-First Search): Va PROFUNDO paso a paso")
        self.log_info("🌐 BFS (Breadth-First Search): Va por NIVELES completos")
        self.log_info("")
        self.log_info("➡️ Ingrese síntomas y seleccione DFS o BFS para comparar")
    
    def draw_node(self, x, y, text, color, node_type):
        """Dibujar un nodo mejorado"""
        if node_type == 'root':
            width, height = 140, 90
            font_size = 11
            border_color = '#1E3A8A'
            border_width = 3
        elif node_type == 'category':
            width, height = 110, 70
            font_size = 10
            border_color = '#7C3AED'
            border_width = 2
        elif node_type == 'symptom':
            width, height = 100, 55
            font_size = 9
            border_color = '#059669'
            border_width = 2
        elif node_type == 'diagnosis':
            width, height = 105, 60
            font_size = 9
            border_color = '#DC2626'
            border_width = 2
        else:
            width, height = 80, 50
            font_size = 9
            border_color = '#2F4F4F'
            border_width = 2
        
        shadow_offset = 3
        shadow_id = self.canvas.create_oval(
            x - width//2 + shadow_offset, y - height//2 + shadow_offset,
            x + width//2 + shadow_offset, y + height//2 + shadow_offset,
            fill='#D1D5DB', outline='', width=0
        )
        
        oval_id = self.canvas.create_oval(x - width//2, y - height//2,
                                         x + width//2, y + height//2,
                                         fill=color, outline=border_color, 
                                         width=border_width)
        
        text_color = '#1F2937' if color == self.colors['default'] else '#FFFFFF'
        if node_type == 'root':
            text_color = '#1E3A8A'
        
        text_id = self.canvas.create_text(x, y, text=text, 
                                         font=('Arial', font_size, 'bold'),
                                         fill=text_color,
                                         width=width-20, justify=tk.CENTER)
        
        indicator_colors = {
            'root': '#1E3A8A',
            'category': '#7C3AED', 
            'symptom': '#059669',
            'diagnosis': '#DC2626'
        }
        
        indicator_id = self.canvas.create_oval(
            x + width//2 - 15, y - height//2 + 5,
            x + width//2 - 5, y - height//2 + 15,
            fill=indicator_colors.get(node_type, '#6B7280'),
            outline='white', width=1
        )
        
        return {
            'oval': oval_id, 
            'text': text_id, 
            'shadow': shadow_id,
            'indicator': indicator_id,
            'x': x, 
            'y': y,
            'type': node_type,
            'color': color,
            'width': width,
            'height': height
        }
    
    def start_search(self, search_type):
        """Iniciar búsqueda con animación"""
        if self.animation_running:
            return
        
        symptom_text = self.symptoms_entry.get().strip()
        if not symptom_text:
            messagebox.showwarning("Advertencia", "Ingrese al menos un síntoma")
            return
        
        self.animation_running = True
        self.log_info(f"Iniciando búsqueda {search_type}...")
        
        thread = Thread(target=self._simulate_search, args=(search_type, symptom_text))
        thread.daemon = True
        thread.start()
    
    def _simulate_search(self, search_type, symptoms_text):
        """Simular búsqueda con animación visual"""
        try:
            symptoms = [s.strip().lower() for s in symptoms_text.split(',')]
            
            self.root.after(0, self.log_info, f"Analizando síntomas: {', '.join(symptoms)}")
            self.root.after(0, self.log_info, f"Ejecutando algoritmo {search_type}...")
            
            self.root.after(0, self.reset_node_colors)
            time.sleep(0.5 / self.speed_var.get())
            
            if search_type == 'DFS':
                traversal_order = self._get_dfs_traversal_order(symptoms)
            else:
                traversal_order = self._get_bfs_traversal_order(symptoms)
            
            for i, (node_key, action, message) in enumerate(traversal_order):
                self.root.after(0, self.log_info, message)
                
                if action == 'visiting':
                    self.root.after(0, self.highlight_node, node_key, self.colors['visiting'])
                elif action == 'visited':
                    self.root.after(0, self.highlight_node, node_key, self.colors['visited'])
                elif action == 'found':
                    self.root.after(0, self.highlight_node, node_key, self.colors['found'])
                
                time.sleep(0.8 / self.speed_var.get())
            
            if search_type == 'DFS':
                results = self._get_dfs_results(symptoms)
            else:
                results = self._get_bfs_results(symptoms)
            
            self.root.after(0, self.show_results, results)
            
        except Exception as e:
            self.root.after(0, self.log_info, f"Error: {e}")
        finally:
            self.animation_running = False
    
    def reset_node_colors(self):
        """Reiniciar colores de todos los nodos"""
        for node_key, node_data in self.tree_nodes.items():
            self.canvas.itemconfig(node_data['oval'], fill=self.colors['default'])
            self.canvas.itemconfig(node_data['text'], fill='#1F2937')
    
    def highlight_node(self, node_key, color):
        """Resaltar un nodo específico"""
        if node_key in self.tree_nodes:
            node = self.tree_nodes[node_key]
            self.canvas.itemconfig(node['oval'], fill=color)
            
            if color in [self.colors['visiting'], self.colors['found']]:
                text_color = '#FFFFFF'
                original_width = node.get('width', 80)
                original_height = node.get('height', 50)
                x, y = node['x'], node['y']
                
                self.canvas.coords(node['oval'], 
                                  x - original_width//2 - 5, y - original_height//2 - 5,
                                  x + original_width//2 + 5, y + original_height//2 + 5)
                
                self.root.after(200, lambda: self.canvas.coords(node['oval'],
                                  x - original_width//2, y - original_height//2,
                                  x + original_width//2, y + original_height//2))
            else:
                text_color = '#1F2937'
            
            self.canvas.itemconfig(node['text'], fill=text_color)
    
    def _get_dfs_traversal_order(self, symptoms):
        """DFS Real: Recorrido paso a paso como en la imagen"""
        traversal = []
        visited = set()
        
        # Estructura del árbol
        tree_structure = {
            'root': ['urinary_symptoms', 'systemic_symptoms', 'pain_symptoms'],
            'urinary_symptoms': ['disuria', 'hematuria'],
            'systemic_symptoms': ['fiebre', 'escalofríos'],
            'pain_symptoms': ['dolor_lumbar'],
            'disuria': ['cistitis_aguda', 'pielonefritis'],
            'hematuria': ['cistitis_hemorrágica', 'pielonefritis'],
            'fiebre': ['pielonefritis_aguda', 'urosepsis'],
            'escalofríos': ['pielonefritis_aguda', 'urosepsis'],
            'dolor_lumbar': ['pielonefritis', 'pielonefritis_aguda', 'urosepsis'],
            'cistitis_aguda': [],
            'pielonefritis': [],
            'cistitis_hemorrágica': [],
            'pielonefritis_aguda': [],
            'urosepsis': []
        }
        
        step_counter = [0]
        
        def dfs_recursive(node):
            """DFS recursivo paso a paso"""
            if node in visited:
                return
            
            visited.add(node)
            step_counter[0] += 1
            step = step_counter[0]
            
            # Determinar si es síntoma encontrado
            is_symptom_found = (
                node in ['disuria', 'hematuria', 'fiebre', 'escalofríos', 'dolor_lumbar'] and
                (node in symptoms or node.replace('_', ' ') in symptoms)
            )
            
            # Determinar acción y mensaje
            if node == 'root':
                action = 'visited'
                message = f"🔍 DFS Paso {step}: Visitando RAÍZ"
            elif node in ['urinary_symptoms', 'systemic_symptoms', 'pain_symptoms']:
                action = 'visited'
                message = f"📁 DFS Paso {step}: Explorando {node.replace('_', ' ')}"
            elif node in ['disuria', 'hematuria', 'fiebre', 'escalofríos', 'dolor_lumbar']:
                if is_symptom_found:
                    action = 'found'
                    message = f"🎯 DFS Paso {step}: ¡ENCONTRADO! {node.replace('_', ' ')}"
                else:
                    action = 'visited'
                    message = f"❌ DFS Paso {step}: {node.replace('_', ' ')} no presente"
            else:  # diagnósticos
                symptom_match = self._check_diagnosis_relevance(node, symptoms)
                if symptom_match:
                    action = 'found'
                    message = f"🏥 DFS Paso {step}: DIAGNÓSTICO - {node.replace('_', ' ')}"
                else:
                    action = 'visited'
                    message = f"⚪ DFS Paso {step}: {node.replace('_', ' ')} evaluado"
            
            traversal.append((node, action, message))
            
            # Explorar hijos UNO POR UNO (profundidad primero)
            children = tree_structure.get(node, [])
            for child in children:
                if child not in visited:
                    dfs_recursive(child)
        
        traversal.append(('root', 'visiting', "🔍 DFS: Iniciando recorrido en PROFUNDIDAD"))
        dfs_recursive('root')
        traversal.append(('root', 'found', "🎯 DFS COMPLETO: Recorrido paso a paso finalizado"))
        
        return traversal
    
    def _get_bfs_traversal_order(self, symptoms):
        """BFS Real: Usa cola (queue) - Amplitud primero"""
        traversal = []
        visited = set()
        
        tree_structure = {
            'root': ['urinary_symptoms', 'systemic_symptoms', 'pain_symptoms'],
            'urinary_symptoms': ['disuria', 'hematuria'],
            'systemic_symptoms': ['fiebre', 'escalofríos'],
            'pain_symptoms': ['dolor_lumbar'],
            'disuria': ['cistitis_aguda', 'pielonefritis'],
            'hematuria': ['cistitis_hemorrágica', 'pielonefritis'],
            'fiebre': ['pielonefritis_aguda', 'urosepsis'],
            'escalofríos': ['pielonefritis_aguda', 'urosepsis'],
            'dolor_lumbar': ['pielonefritis', 'pielonefritis_aguda', 'urosepsis'],
            'cistitis_aguda': [],
            'pielonefritis': [],
            'cistitis_hemorrágica': [],
            'pielonefritis_aguda': [],
            'urosepsis': []
        }
        
        queue = deque(['root'])
        
        traversal.append(('root', 'visiting', "🌐 BFS: Iniciando con COLA (Queue) - FIFO"))
        
        while queue:
            current = queue.popleft()
            
            if current in visited:
                continue
                
            visited.add(current)
            
            is_symptom_found = (
                current in ['disuria', 'hematuria', 'fiebre', 'escalofríos', 'dolor_lumbar'] and
                (current in symptoms or current.replace('_', ' ') in symptoms)
            )
            
            if current == 'root':
                action = 'visited'
                message = "✅ BFS: Procesando RAÍZ"
            elif current in ['urinary_symptoms', 'systemic_symptoms', 'pain_symptoms']:
                action = 'visited'
                message = f"📁 BFS: Procesando categoría {current.replace('_', ' ')}"
            elif current in ['disuria', 'hematuria', 'fiebre', 'escalofríos', 'dolor_lumbar']:
                if is_symptom_found:
                    action = 'found'
                    message = f"🎯 BFS: ¡SÍNTOMA ENCONTRADO! {current.replace('_', ' ')}"
                else:
                    action = 'visited'
                    message = f"❌ BFS: Síntoma {current.replace('_', ' ')} no presente"
            else:
                symptom_match = self._check_diagnosis_relevance(current, symptoms)
                if symptom_match:
                    action = 'found'
                    message = f"🏥 BFS: DIAGNÓSTICO RELEVANTE - {current.replace('_', ' ')}"
                else:
                    action = 'visited'
                    message = f"⚪ BFS: Diagnóstico {current.replace('_', ' ')} evaluado"
            
            traversal.append((current, action, message))
            
            children = tree_structure.get(current, [])
            for child in children:
                if child not in visited and child not in queue:
                    queue.append(child)
                    traversal.append((child, 'visiting', f"📥 BFS: Agregando {child.replace('_', ' ')} a la COLA"))
        
        traversal.append(('root', 'found', "🎯 BFS: RECORRIDO COMPLETO - Todos los nodos visitados"))
        return traversal
    
    def _check_diagnosis_relevance(self, diagnosis, symptoms):
        """Verificar si un diagnóstico es relevante"""
        diagnosis_symptoms = {
            'cistitis_aguda': ['disuria'],
            'pielonefritis': ['disuria', 'hematuria', 'dolor lumbar'],
            'cistitis_hemorrágica': ['hematuria'],
            'pielonefritis_aguda': ['fiebre', 'escalofríos', 'dolor lumbar'],
            'urosepsis': ['fiebre', 'escalofríos', 'dolor lumbar']
        }
        
        required_symptoms = diagnosis_symptoms.get(diagnosis, [])
        return any(symptom in symptoms or symptom.replace(' ', '_') in symptoms for symptom in required_symptoms)
    
    def _get_dfs_results(self, symptoms):
        """Obtener resultados DFS"""
        results = []
        
        if 'fiebre' in symptoms:
            results.append(("Pielonefritis", 0.85))
        if 'disuria' in symptoms:
            results.append(("Cistitis Aguda", 0.70))
        if 'dolor lumbar' in symptoms:
            results.append(("Pielonefritis", 0.75))
        if 'hematuria' in symptoms:
            results.append(("Cistitis Hemorrágica", 0.65))
        if 'escalofríos' in symptoms:
            results.append(("Urosepsis", 0.80))
        
        if not results:
            results.append(("ITU No Complicada", 0.50))
        
        return sorted(results, key=lambda x: x[1], reverse=True)
    
    def _get_bfs_results(self, symptoms):
        """Obtener resultados BFS"""
        results = []
        
        symptom_patterns = {
            'disuria': [("Cistitis Aguda", 0.75), ("ITU No Complicada", 0.60)],
            'fiebre': [("Pielonefritis", 0.90), ("Urosepsis", 0.75)],
            'hematuria': [("Cistitis Hemorrágica", 0.70), ("Pielonefritis", 0.65)],
            'escalofríos': [("Urosepsis", 0.85), ("Pielonefritis Aguda", 0.80)],
            'dolor lumbar': [("Pielonefritis", 0.80), ("Pielonefritis Aguda", 0.75)]
        }
        
        diagnosis_scores = {}
        for symptom in symptoms:
            if symptom in symptom_patterns:
                for diagnosis, score in symptom_patterns[symptom]:
                    if diagnosis in diagnosis_scores:
                        diagnosis_scores[diagnosis] = max(diagnosis_scores[diagnosis], score)
                    else:
                        diagnosis_scores[diagnosis] = score
        
        results = [(diag, score) for diag, score in diagnosis_scores.items()]
        
        if not results:
            results.append(("ITU No Complicada", 0.50))
        
        return sorted(results, key=lambda x: x[1], reverse=True)
    
    def show_results(self, results):
        """Mostrar resultados del diagnóstico"""
        self.log_info("🏥 === RESULTADOS DEL DIAGNÓSTICO ===")
        self.log_info("")
        
        for i, (diagnosis, confidence) in enumerate(results, 1):
            confidence_text = f"{confidence:.1%}"
            if confidence >= 0.8:
                icon = "🟢"
            elif confidence >= 0.6:
                icon = "🟡"
            else:
                icon = "🟠"
            
            self.log_info(f"{icon} {i}. {diagnosis}: {confidence_text}")
        
        self.log_info("")
        self.log_info("⚠️ NOTA: Solo para fines educativos")
        self.log_info("💡 Consulte a un médico para diagnóstico real")
        self.log_info("=== FIN DE RESULTADOS ===")
    
    def reset_visualization(self):
        """Reiniciar visualización"""
        self.animation_running = False
        self.create_simple_tree()
        self.clear_info()
        self.log_info("🔄 Visualización reiniciada")
        self.log_info("➡️ Ingrese síntomas y seleccione DFS o BFS")
    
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