"""
Simple test script to verify the UTI diagnostic system works correctly
"""

import sys
import os

# Add src to path
src_path = os.path.join(os.path.dirname(__file__), 'src')
sys.path.insert(0, src_path)

# Add project root to path
sys.path.insert(0, os.path.dirname(__file__))

# Import using absolute paths
from src.diagnostic_engine import DiagnosticEngine
from src.models.symptom import Symptom
from src.utils.data_loader import DataLoader

def test_basic_functionality():
    """Test basic functionality of the diagnostic system"""
    print("=== Prueba del Sistema de Diagnóstico UTI ===")
    
    # Initialize components
    engine = DiagnosticEngine()
    data_loader = DataLoader()
    
    # Load data
    symptoms_data = data_loader.load_symptoms_data()
    engine.load_medical_data(symptoms_data)
    
    print(f"✓ Árbol de búsqueda creado con {engine.search_tree.get_node_count()} nodos")
    
    # Test with UTI symptoms
    test_symptoms = [
        Symptom("Disuria"),
        Symptom("Fiebre"), 
        Symptom("Dolor lumbar")
    ]
    
    print(f"\n--- Probando con síntomas: {[s.name for s in test_symptoms]} ---")
    
    # Test DFS
    dfs_result = engine.diagnose_dfs(test_symptoms)
    print(f"DFS - Nodos visitados: {dfs_result['search_details']['nodes_visited']}")
    print(f"DFS - Síntomas encontrados: {dfs_result['symptoms_found']}/{dfs_result['total_symptoms']}")
    
    # Test BFS
    bfs_result = engine.diagnose_bfs(test_symptoms)
    print(f"BFS - Nodos visitados: {bfs_result['search_details']['nodes_visited']}")
    print(f"BFS - Síntomas encontrados: {bfs_result['symptoms_found']}/{bfs_result['total_symptoms']}")
    
    # Show available symptoms in knowledge base
    print(f"\n--- Síntomas disponibles en la base de conocimiento ---")
    available_symptoms = engine.medical_knowledge.get_all_symptoms()
    print(f"Total de síntomas: {len(available_symptoms)}")
    for i, symptom in enumerate(available_symptoms[:10]):  # Show first 10
        print(f"  {i+1}. {symptom}")
    if len(available_symptoms) > 10:
        print(f"  ... y {len(available_symptoms) - 10} más")
    
    # Test with exact symptom names from knowledge base
    if available_symptoms:
        print(f"\n--- Probando con síntoma conocido: {available_symptoms[0]} ---")
        exact_symptom = [Symptom(available_symptoms[0])]
        
        dfs_result_exact = engine.diagnose_dfs(exact_symptom)
        print(f"DFS con síntoma conocido - Encontrados: {dfs_result_exact['symptoms_found']}")
        
        if dfs_result_exact['primary_diagnosis']:
            diagnosis_name, diagnosis_data = dfs_result_exact['primary_diagnosis']
            print(f"Diagnóstico: {diagnosis_name} (Confianza: {diagnosis_data['confidence']:.2%})")
    
    print("\n✓ Pruebas completadas exitosamente")

if __name__ == "__main__":
    test_basic_functionality()