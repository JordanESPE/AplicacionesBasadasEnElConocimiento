"""
Demo simplificado del sistema de diagnóstico UTI
"""

import sys
import os

# Añadir src al path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from src.diagnostic_engine import DiagnosticEngine
from src.models.symptom import Symptom
from src.utils.data_loader import DataLoader

def demo_simple():
    """Demo simple con menos nodos"""
    print("=== DEMO: Sistema de Diagnóstico UTI Simplificado ===")
    print("Algoritmos de búsqueda: DFS vs BFS")
    print("=" * 55)
    
    # Inicializar sistema
    engine = DiagnosticEngine()
    data_loader = DataLoader()
    symptoms_data = data_loader.load_symptoms_data()
    engine.load_medical_data(symptoms_data)
    
    # Mostrar estructura del árbol
    print("\nEstructura del árbol de diagnóstico:")
    print("-" * 40)
    engine.search_tree.print_tree()
    
    # Casos de prueba
    test_cases = [
        ["disuria"],
        ["fiebre"],
        ["disuria", "fiebre"],
        ["hematuria", "escalofrios"]
    ]
    
    for i, symptoms_list in enumerate(test_cases, 1):
        print(f"\n{'='*60}")
        print(f"CASO DE PRUEBA {i}: {', '.join(symptoms_list)}")
        print(f"{'='*60}")
        
        symptoms = [Symptom(name) for name in symptoms_list]
        
        # DFS
        print(f"\n--- BÚSQUEDA DFS ---")
        dfs_result = engine.diagnose_dfs(symptoms)
        show_result_summary(dfs_result)
        
        # BFS  
        print(f"\n--- BÚSQUEDA BFS ---")
        bfs_result = engine.diagnose_bfs(symptoms)
        show_result_summary(bfs_result)
        
        # Comparación
        print(f"\n--- COMPARACIÓN ---")
        print(f"DFS: {dfs_result['search_details']['nodes_visited']} nodos visitados, "
              f"{dfs_result['execution_time']:.4f}s")
        print(f"BFS: {bfs_result['search_details']['nodes_visited']} nodos visitados, "
              f"{bfs_result['execution_time']:.4f}s")
        
        if dfs_result['primary_diagnosis'] and bfs_result['primary_diagnosis']:
            dfs_diag = dfs_result['primary_diagnosis'][0]
            bfs_diag = bfs_result['primary_diagnosis'][0]
            if dfs_diag == bfs_diag:
                print(f"✓ Ambos algoritmos coinciden: {dfs_diag}")
            else:
                print(f"⚠ Diagnósticos diferentes - DFS: {dfs_diag}, BFS: {bfs_diag}")


def show_result_summary(result):
    """Mostrar resumen de resultados"""
    print(f"Nodos visitados: {result['search_details']['nodes_visited']}")
    print(f"Síntomas encontrados: {result['symptoms_found']}/{result['total_symptoms']}")
    
    if result['primary_diagnosis']:
        diagnosis_name, diagnosis_data = result['primary_diagnosis']
        print(f"Diagnóstico: {diagnosis_name} ({diagnosis_data['confidence']:.1%} confianza)")
    else:
        print("Sin diagnóstico definitivo")


if __name__ == "__main__":
    demo_simple()