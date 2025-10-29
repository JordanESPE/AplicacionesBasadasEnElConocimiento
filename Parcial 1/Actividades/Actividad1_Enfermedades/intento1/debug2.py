"""
Extended debug to see what happens in _process_search_results
"""

import sys
import os

src_path = os.path.join(os.path.dirname(__file__), 'src')
sys.path.insert(0, src_path)
sys.path.insert(0, os.path.dirname(__file__))

from src.diagnostic_engine import DiagnosticEngine
from src.models.symptom import Symptom
from src.utils.data_loader import DataLoader

def debug_processing():
    """Debug the result processing"""
    print("=== DEBUG: Procesamiento de Resultados ===")
    
    # Initialize system
    engine = DiagnosticEngine()
    data_loader = DataLoader()
    symptoms_data = data_loader.load_symptoms_data()
    engine.load_medical_data(symptoms_data)
    
    # Test with one symptom
    test_symptom = [Symptom("Disuria")]
    
    # Get search targets
    symptom_targets = [f"symptom_{symptom.name.lower().replace(' ', '_')}" 
                      for symptom in test_symptom]
    
    # Run DFS search directly
    dfs_results = engine.dfs_search.search(engine.search_tree, symptom_targets)
    
    print(f"--- Análisis de Resultados DFS ---")
    print(f"Nodos encontrados: {len(dfs_results['found_nodes'])}")
    
    found_symptoms = dfs_results.get('found_nodes', [])
    diagnosis_candidates = {}
    
    for i, node in enumerate(found_symptoms):
        print(f"\nNodo {i+1}: {node.node_id} (tipo: '{node.node_type}')")
        print(f"  Data: {node.data}")
        print(f"  ¿Es síntoma?: {node.node_type.startswith('symptom_')}")
        
        if node.node_type.startswith('symptom_'):
            print(f"  Procesando como síntoma...")
            print(f"  Hijos: {len(node.children)}")
            
            for j, child in enumerate(node.children):
                print(f"    Hijo {j+1}: {child.node_id} (tipo: '{child.node_type}')")
                print(f"      Data: {child.data}")
                print(f"      ¿Es diagnóstico?: {child.node_type.startswith('diagnosis_')}")
                
                if child.node_type.startswith('diagnosis_'):
                    diagnosis_name = child.data
                    confidence = child.metadata.get('confidence', 0.5)
                    print(f"      Agregando diagnóstico: {diagnosis_name} (confianza: {confidence})")
                    
                    if diagnosis_name not in diagnosis_candidates:
                        diagnosis_candidates[diagnosis_name] = {
                            'confidence': 0.0,
                            'supporting_symptoms': [],
                            'metadata': child.metadata
                        }
                    
                    diagnosis_candidates[diagnosis_name]['confidence'] += confidence
                    diagnosis_candidates[diagnosis_name]['supporting_symptoms'].append(node.data)
    
    print(f"\n--- Diagnósticos Candidatos ---")
    for name, data in diagnosis_candidates.items():
        print(f"  {name}: {data['confidence']:.3f}")
    
    # Now test the actual method
    print(f"\n--- Resultado del Método Real ---")
    result = engine._process_search_results(dfs_results, test_symptom, "DFS")
    print(f"Síntomas encontrados: {result['symptoms_found']}")
    print(f"Candidatos: {len(result['diagnosis_candidates'])}")
    if result['primary_diagnosis']:
        name, data = result['primary_diagnosis']
        print(f"Diagnóstico principal: {name} ({data['confidence']:.3f})")

if __name__ == "__main__":
    debug_processing()