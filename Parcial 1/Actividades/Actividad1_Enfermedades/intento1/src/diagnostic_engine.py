"""
Diagnostic Engine - Core module for UTI diagnosis using search trees
"""

from typing import List, Dict, Any, Tuple
from .models.symptom import Symptom
from .models.diagnosis import Diagnosis
from .models.search_tree import SearchTree, TreeNode
from .algorithms.dfs_search import DFSSearch
from .algorithms.bfs_search import BFSSearch
from .utils.medical_knowledge import MedicalKnowledge
import time


class DiagnosticEngine:
    """Main engine for UTI diagnostic system using search trees"""
    
    def __init__(self):
        self.medical_knowledge = MedicalKnowledge()
        self.search_tree = None
        self.dfs_search = DFSSearch()
        self.bfs_search = BFSSearch()
    
    def load_medical_data(self, symptoms_data: Dict[str, Any]) -> None:
        """Load medical knowledge and build the search tree"""
        self.medical_knowledge.load_data(symptoms_data)
        self.search_tree = self._build_search_tree()
        print(f"Árbol de búsqueda construido con {self.search_tree.get_node_count()} nodos")
    
    def _build_search_tree(self) -> SearchTree:
        """Build the search tree from medical knowledge"""
        tree = SearchTree()
        
        # Create root node
        root = TreeNode("root", "Sistema de Diagnóstico UTI")
        tree.set_root(root)
        
        # Build tree structure based on medical knowledge
        self._build_symptom_branches(root)
        
        return tree
    
    def _build_symptom_branches(self, parent_node: TreeNode) -> None:
        """Build branches for different symptom categories"""
        symptom_categories = self.medical_knowledge.get_symptom_categories()
        
        for category, symptoms in symptom_categories.items():
            category_node = TreeNode(f"category_{category}", f"Categoría: {category}")
            parent_node.add_child(category_node)
            
            for symptom_info in symptoms:
                symptom_id = f"symptom_{symptom_info['name'].lower().replace(' ', '_')}"
                symptom_node = TreeNode(
                    symptom_id,
                    symptom_info['name'],
                    {
                        'severity': symptom_info.get('severity', 'medium'),
                        'frequency': symptom_info.get('frequency', 0.5),
                        'diagnostic_weight': symptom_info.get('weight', 1.0)
                    }
                )
                category_node.add_child(symptom_node)
                
                # Add diagnosis possibilities for this symptom
                diagnoses = symptom_info.get('diagnoses', [])
                for diagnosis_info in diagnoses:
                    diagnosis_id = f"diagnosis_{diagnosis_info['name'].lower().replace(' ', '_')}"
                    diagnosis_node = TreeNode(
                        diagnosis_id,
                        diagnosis_info['name'],
                        {
                            'confidence': diagnosis_info.get('confidence', 0.5),
                            'severity': diagnosis_info.get('severity', 'medium'),
                            'treatment': diagnosis_info.get('treatment', 'Consultar médico')
                        }
                    )
                    symptom_node.add_child(diagnosis_node)
    
    def diagnose_dfs(self, symptoms: List[Symptom]) -> Dict[str, Any]:
        """Perform diagnosis using Depth-First Search"""
        start_time = time.time()
        
        if not self.search_tree:
            raise ValueError("Medical data not loaded. Call load_medical_data() first.")
        
        # Convert symptoms to search targets
        symptom_targets = [f"symptom_{symptom.name.lower().replace(' ', '_')}" 
                          for symptom in symptoms]
        
        # Perform DFS search
        search_results = self.dfs_search.search(self.search_tree, symptom_targets)
        
        # Process results to generate diagnosis
        diagnosis_result = self._process_search_results(search_results, symptoms, "DFS")
        diagnosis_result['execution_time'] = time.time() - start_time
        
        return diagnosis_result
    
    def diagnose_bfs(self, symptoms: List[Symptom]) -> Dict[str, Any]:
        """Perform diagnosis using Breadth-First Search"""
        start_time = time.time()
        
        if not self.search_tree:
            raise ValueError("Medical data not loaded. Call load_medical_data() first.")
        
        # Convert symptoms to search targets
        symptom_targets = [f"symptom_{symptom.name.lower().replace(' ', '_')}" 
                          for symptom in symptoms]
        
        # Perform BFS search
        search_results = self.bfs_search.search(self.search_tree, symptom_targets)
        
        # Process results to generate diagnosis
        diagnosis_result = self._process_search_results(search_results, symptoms, "BFS")
        diagnosis_result['execution_time'] = time.time() - start_time
        
        return diagnosis_result
    
    def _process_search_results(self, search_results: Dict[str, Any], 
                              symptoms: List[Symptom], algorithm: str) -> Dict[str, Any]:
        """Process search results to generate final diagnosis"""
        found_symptoms = search_results.get('found_nodes', [])
        search_path = search_results.get('search_path', [])
        
        # Calculate diagnosis confidence with weighted approach
        diagnosis_candidates = {}
        
        for node in found_symptoms:
            if node.node_type == 'symptom':
                # Get symptom weight and frequency
                symptom_weight = node.metadata.get('diagnostic_weight', 1.0)
                symptom_frequency = node.metadata.get('frequency', 0.5)
                
                # Get diagnosis children
                for child in node.children:
                    if child.node_type == 'diagnosis':
                        diagnosis_name = child.data
                        base_confidence = child.metadata.get('confidence', 0.5)
                        
                        # Calculate weighted confidence
                        # Formula: base_confidence * symptom_weight * symptom_frequency
                        weighted_confidence = base_confidence * symptom_weight * symptom_frequency
                        
                        if diagnosis_name not in diagnosis_candidates:
                            diagnosis_candidates[diagnosis_name] = {
                                'confidence': 0.0,
                                'supporting_symptoms': [],
                                'metadata': child.metadata,
                                'symptom_count': 0
                            }
                        
                        diagnosis_candidates[diagnosis_name]['confidence'] += weighted_confidence
                        diagnosis_candidates[diagnosis_name]['supporting_symptoms'].append(node.data)
                        diagnosis_candidates[diagnosis_name]['symptom_count'] += 1
        
        # Apply diminishing returns for multiple symptoms and cap at reasonable maximum
        for diagnosis_data in diagnosis_candidates.values():
            symptom_count = diagnosis_data['symptom_count']
            raw_confidence = diagnosis_data['confidence']
            
            # Apply diminishing returns: each additional symptom contributes less
            if symptom_count > 1:
                # Formula: confidence * (1 + 0.3 * (symptom_count - 1))
                multiplier = 1 + 0.3 * (symptom_count - 1)
                adjusted_confidence = raw_confidence * multiplier
            else:
                adjusted_confidence = raw_confidence
            
            # Cap confidence at 0.95 (95%) to be realistic
            diagnosis_data['confidence'] = min(adjusted_confidence, 0.95)
        
        # Select most likely diagnosis
        primary_diagnosis = None
        if diagnosis_candidates:
            primary_diagnosis = max(diagnosis_candidates.items(), 
                                  key=lambda x: x[1]['confidence'])
        
        return {
            'algorithm': algorithm,
            'symptoms_found': len(found_symptoms),
            'total_symptoms': len(symptoms),
            'search_path_length': len(search_path),
            'diagnosis_candidates': diagnosis_candidates,
            'primary_diagnosis': primary_diagnosis,
            'confidence_score': primary_diagnosis[1]['confidence'] if primary_diagnosis else 0.0,
            'search_details': {
                'nodes_visited': search_results.get('nodes_visited', 0),
                'search_path': [node.node_id for node in search_path]
            }
        }
    
    def print_diagnosis_result(self, result: Dict[str, Any], algorithm_name: str) -> None:
        """Print formatted diagnosis result"""
        print(f"\n{'='*50}")
        print(f"Resultado del diagnóstico ({algorithm_name}):")
        print(f"{'='*50}")
        
        print(f"Síntomas encontrados: {result['symptoms_found']}/{result['total_symptoms']}")
        print(f"Longitud del camino de búsqueda: {result['search_path_length']}")
        print(f"Nodos visitados: {result['search_details']['nodes_visited']}")
        print(f"Tiempo de ejecución: {result['execution_time']:.4f} segundos")
        
        if result['primary_diagnosis']:
            diagnosis_name, diagnosis_data = result['primary_diagnosis']
            print(f"\nDiagnóstico principal: {diagnosis_name}")
            print(f"Confianza: {diagnosis_data['confidence']:.2%}")
            print(f"Síntomas que lo apoyan: {', '.join(diagnosis_data['supporting_symptoms'])}")
            print(f"Severidad: {diagnosis_data['metadata'].get('severity', 'No especificada')}")
        else:
            print("\nNo se pudo determinar un diagnóstico con los síntomas proporcionados.")
        
        # Show all candidates
        if len(result['diagnosis_candidates']) > 1:
            print("\nOtros diagnósticos posibles:")
            for diagnosis_name, diagnosis_data in result['diagnosis_candidates'].items():
                if result['primary_diagnosis'] and diagnosis_name != result['primary_diagnosis'][0]:
                    print(f"  - {diagnosis_name}: {diagnosis_data['confidence']:.2%}")
    
    def compare_algorithms(self, dfs_result: Dict[str, Any], bfs_result: Dict[str, Any]) -> None:
        """Compare results from both algorithms"""
        print(f"\n{'='*50}")
        print("Comparación de Algoritmos:")
        print(f"{'='*50}")
        
        print(f"DFS - Tiempo: {dfs_result['execution_time']:.4f}s, "
              f"Nodos visitados: {dfs_result['search_details']['nodes_visited']}")
        print(f"BFS - Tiempo: {bfs_result['execution_time']:.4f}s, "
              f"Nodos visitados: {bfs_result['search_details']['nodes_visited']}")
        
        # Compare diagnoses
        dfs_diagnosis = dfs_result['primary_diagnosis'][0] if dfs_result['primary_diagnosis'] else "Ninguno"
        bfs_diagnosis = bfs_result['primary_diagnosis'][0] if bfs_result['primary_diagnosis'] else "Ninguno"
        
        print(f"\nDiagnóstico DFS: {dfs_diagnosis}")
        print(f"Diagnóstico BFS: {bfs_diagnosis}")
        
        if dfs_diagnosis == bfs_diagnosis and dfs_diagnosis != "Ninguno":
            print("✓ Ambos algoritmos coinciden en el diagnóstico")
        elif dfs_diagnosis != bfs_diagnosis:
            print("⚠ Los algoritmos difieren en el diagnóstico")
            if dfs_result['confidence_score'] > bfs_result['confidence_score']:
                print("  DFS muestra mayor confianza")
            elif bfs_result['confidence_score'] > dfs_result['confidence_score']:
                print("  BFS muestra mayor confianza")