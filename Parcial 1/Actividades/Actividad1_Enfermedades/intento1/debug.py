"""
Debug script to understand what's happening in the diagnostic system
"""

import sys
import os

src_path = os.path.join(os.path.dirname(__file__), 'src')
sys.path.insert(0, src_path)
sys.path.insert(0, os.path.dirname(__file__))

from src.diagnostic_engine import DiagnosticEngine
from src.models.symptom import Symptom
from src.utils.data_loader import DataLoader

def debug_system():
    """Debug the diagnostic system to understand the issues"""
    print("=== DEBUG: Sistema de Diagnóstico UTI ===")
    
    # Initialize system
    engine = DiagnosticEngine()
    data_loader = DataLoader()
    symptoms_data = data_loader.load_symptoms_data()
    engine.load_medical_data(symptoms_data)
    
    # Print tree structure
    print(f"\n--- Estructura del Árbol ---")
    engine.search_tree.print_tree()
    
    # Test with one symptom
    test_symptom = [Symptom("Disuria")]
    print(f"\n--- Probando con: {test_symptom[0].name} ---")
    
    # Get search targets
    symptom_targets = [f"symptom_{symptom.name.lower().replace(' ', '_')}" 
                      for symptom in test_symptom]
    print(f"Buscando nodos: {symptom_targets}")
    
    # Check if nodes exist
    for target in symptom_targets:
        node = engine.search_tree.find_node(target)
        if node:
            print(f"✓ Encontrado nodo: {node.node_id} - {node.data}")
            print(f"  Hijos: {len(node.children)}")
            for child in node.children:
                print(f"    - {child.node_id}: {child.data}")
        else:
            print(f"✗ No encontrado: {target}")
    
    # Run DFS search directly
    dfs_results = engine.dfs_search.search(engine.search_tree, symptom_targets)
    print(f"\n--- Resultados DFS ---")
    print(f"Nodos encontrados: {len(dfs_results['found_nodes'])}")
    for node in dfs_results['found_nodes']:
        print(f"  - {node.node_id}: {node.data}")
        print(f"    Hijos: {len(node.children)}")
        for child in node.children:
            print(f"      - {child.node_id}: {child.data} (metadata: {child.metadata})")

if __name__ == "__main__":
    debug_system()