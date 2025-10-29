"""
UTI Diagnostic Search Tree System
Main application entry point
"""

from src.diagnostic_engine import DiagnosticEngine
from src.models.symptom import Symptom
from src.utils.data_loader import DataLoader


def main():
    """Main function to run the UTI diagnostic system"""
    print("=== Sistema de Diagnóstico de Infección de Vías Urinarias ===")
    print("Este sistema utiliza algoritmos de búsqueda DFS y BFS para el diagnóstico")
    
    # Initialize the diagnostic engine
    engine = DiagnosticEngine()
    
    # Load medical data
    data_loader = DataLoader()
    symptoms_data = data_loader.load_symptoms_data()
    engine.load_medical_data(symptoms_data)
    
    print("\nBienvenido al sistema de diagnóstico UTI")
    print("Ingrese los síntomas del paciente (separados por comas):")
    
    while True:
        try:
            # Get user input
            user_input = input("\nSíntomas (o 'salir' para terminar): ").strip()
            
            if user_input.lower() in ['salir', 'exit', 'quit']:
                print("¡Hasta luego!")
                break
            
            if not user_input:
                print("Por favor, ingrese al menos un síntoma.")
                continue
            
            # Parse symptoms
            symptom_names = [s.strip() for s in user_input.split(',')]
            symptoms = [Symptom(name) for name in symptom_names if name]
            
            if not symptoms:
                print("No se detectaron síntomas válidos.")
                continue
            
            print(f"\nAnalizando síntomas: {[s.name for s in symptoms]}")
            
            # Perform diagnosis using both algorithms
            print("\n--- Diagnóstico usando DFS ---")
            dfs_result = engine.diagnose_dfs(symptoms)
            engine.print_diagnosis_result(dfs_result, "DFS")
            
            print("\n--- Diagnóstico usando BFS ---")
            bfs_result = engine.diagnose_bfs(symptoms)
            engine.print_diagnosis_result(bfs_result, "BFS")
            
            # Compare results
            engine.compare_algorithms(dfs_result, bfs_result)
            
        except KeyboardInterrupt:
            print("\n\n¡Hasta luego!")
            break
        except Exception as e:
            print(f"\nError: {e}")
            print("Por favor, intente de nuevo.")


if __name__ == "__main__":
    main()