"""
Script de depuración para verificar la construcción del árbol
"""

import sys
import os

# Añadir src al path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from src.diagnostic_engine import DiagnosticEngine
from src.utils.data_loader import DataLoader

def debug_tree():
    """Depurar la construcción del árbol"""
    engine = DiagnosticEngine()
    data_loader = DataLoader()
    symptoms_data = data_loader.load_symptoms_data()
    
    print("Datos de síntomas cargados:")
    print(f"Claves principales: {list(symptoms_data.keys()) if symptoms_data else 'No hay datos'}")
    
    engine.load_medical_data(symptoms_data)
    
    if engine.search_tree and engine.search_tree.root:
        print(f"Árbol construido con {engine.search_tree.get_node_count()} nodos")
        print("Estructura del árbol:")
        engine.search_tree.print_tree()
        
        # Ver categorías de síntomas
        categories = engine.medical_knowledge.get_symptom_categories()
        print(f"\nCategorías de síntomas: {list(categories.keys())}")
        for cat, symptoms in categories.items():
            print(f"  {cat}: {len(symptoms)} síntomas")
    else:
        print("Error: No se pudo construir el árbol")

if __name__ == "__main__":
    debug_tree()