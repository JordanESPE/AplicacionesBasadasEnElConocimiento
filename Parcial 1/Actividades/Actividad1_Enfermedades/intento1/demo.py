"""
Demo script to show UTI diagnostic system in action
"""

import sys
import os

# Add src to path  
src_path = os.path.join(os.path.dirname(__file__), 'src')
sys.path.insert(0, src_path)
sys.path.insert(0, os.path.dirname(__file__))

from src.diagnostic_engine import DiagnosticEngine
from src.models.symptom import Symptom
from src.utils.data_loader import DataLoader

def run_demo():
    """Run a demonstration of the UTI diagnostic system"""
    print("=== DEMO: Sistema de Diagnóstico de Infección de Vías Urinarias ===")
    
    # Initialize system
    engine = DiagnosticEngine()
    data_loader = DataLoader()
    symptoms_data = data_loader.load_symptoms_data()
    engine.load_medical_data(symptoms_data)
    
    # Test cases
    test_cases = [
        {
            "name": "Caso 1: Cistitis Aguda",
            "symptoms": ["Disuria", "Polaquiuria", "Urgencia miccional"]
        },
        {
            "name": "Caso 2: Pielonefritis Aguda", 
            "symptoms": ["Disuria", "Fiebre", "Dolor lumbar", "Escalofríos"]
        },
        {
            "name": "Caso 3: ITU Complicada",
            "symptoms": ["Hematuria", "Fiebre", "Malestar general"]
        }
    ]
    
    for test_case in test_cases:
        print(f"\n{'='*60}")
        print(f"{test_case['name']}")
        print(f"{'='*60}")
        
        symptoms = [Symptom(name) for name in test_case['symptoms']]
        print(f"Síntomas: {test_case['symptoms']}")
        
        # DFS Analysis
        print(f"\n--- Análisis DFS ---")
        dfs_result = engine.diagnose_dfs(symptoms)
        if dfs_result['primary_diagnosis']:
            diagnosis_name, diagnosis_data = dfs_result['primary_diagnosis']
            print(f"Diagnóstico: {diagnosis_name}")
            print(f"Confianza: {diagnosis_data['confidence']:.1%}")
            print(f"Tiempo: {dfs_result['execution_time']:.4f}s")
        else:
            print("No se pudo determinar un diagnóstico")
        
        # BFS Analysis
        print(f"\n--- Análisis BFS ---")
        bfs_result = engine.diagnose_bfs(symptoms)
        if bfs_result['primary_diagnosis']:
            diagnosis_name, diagnosis_data = bfs_result['primary_diagnosis']
            print(f"Diagnóstico: {diagnosis_name}")
            print(f"Confianza: {diagnosis_data['confidence']:.1%}")
            print(f"Tiempo: {bfs_result['execution_time']:.4f}s")
        else:
            print("No se pudo determinar un diagnóstico")
        
        # Performance comparison
        print(f"\n--- Comparación de Rendimiento ---")
        print(f"DFS: {dfs_result['search_details']['nodes_visited']} nodos visitados")
        print(f"BFS: {bfs_result['search_details']['nodes_visited']} nodos visitados")
        
        if dfs_result['execution_time'] < bfs_result['execution_time']:
            print("DFS fue más rápido")
        elif bfs_result['execution_time'] < dfs_result['execution_time']:
            print("BFS fue más rápido")
        else:
            print("Ambos algoritmos tuvieron el mismo tiempo")

if __name__ == "__main__":
    run_demo()