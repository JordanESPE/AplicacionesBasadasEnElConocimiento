"""
Medical Knowledge Base for UTI diagnosis
"""

from typing import Dict, Any, List


class MedicalKnowledge:
    """Medical knowledge base for UTI symptoms and diagnoses"""
    
    def __init__(self):
        """Initialize the medical knowledge base"""
        self.symptoms_data: Dict[str, Any] = {}
        self._load_default_knowledge()
    
    def _load_default_knowledge(self) -> None:
        """Load default medical knowledge about UTI - Based on medical literature"""
        self.symptoms_data = {
            "urinary_symptoms": {
                "disuria": {
                    "name": "Disuria",
                    "severity": "medium",
                    "frequency": 0.85,  # Muy común en ITU (85% de casos)
                    "weight": 2.0,
                    "diagnoses": [
                        {
                            "name": "Cistitis Aguda",
                            "confidence": 0.75,  # Disuria es muy indicativa de cistitis
                            "severity": "medium"
                        },
                        {
                            "name": "Pielonefritis",
                            "confidence": 0.45,  # Menos específica para pielonefritis
                            "severity": "high"
                        }
                    ]
                },
                "hematuria": {
                    "name": "Hematuria",
                    "severity": "high",
                    "frequency": 0.35,  # Presente en ~35% de ITU
                    "weight": 2.2,
                    "diagnoses": [
                        {
                            "name": "Cistitis Hemorrágica",
                            "confidence": 0.80,  # Hematuria es muy sugestiva
                            "severity": "high"
                        },
                        {
                            "name": "Pielonefritis",
                            "confidence": 0.40,  # Puede ocurrir pero menos específica
                            "severity": "high"
                        }
                    ]
                }
            },
            "systemic_symptoms": {
                "fiebre": {
                    "name": "Fiebre",
                    "severity": "high",
                    "frequency": 0.65,  # Común en ITU altas (65% en pielonefritis)
                    "weight": 3.5,      # Peso alto: indica infección sistémica
                    "diagnoses": [
                        {
                            "name": "Pielonefritis Aguda",
                            "confidence": 0.85,  # Fiebre es muy indicativa
                            "severity": "high"
                        },
                        {
                            "name": "Urosepsis",
                            "confidence": 0.60,  # Puede indicar sepsis
                            "severity": "critical"
                        }
                    ]
                },
                "escalofrios": {
                    "name": "Escalofríos",
                    "severity": "high",
                    "frequency": 0.45,  # Menos común pero muy significativo
                    "weight": 3.0,      # Peso alto: indica bacteremia
                    "diagnoses": [
                        {
                            "name": "Pielonefritis Aguda",
                            "confidence": 0.80,  # Muy sugestivo de pielonefritis
                            "severity": "high"
                        },
                        {
                            "name": "Urosepsis",
                            "confidence": 0.70,  # Indicativo de sepsis
                            "severity": "critical"
                        }
                    ]
                }
            },
            "pain_symptoms": {
                "dolor_lumbar": {
                    "name": "Dolor Lumbar",
                    "severity": "high",
                    "frequency": 0.70,  # Muy común en pielonefritis (70%)
                    "weight": 2.8,      # Peso alto: muy específico
                    "diagnoses": [
                        {
                            "name": "Pielonefritis Aguda",
                            "confidence": 0.85,  # Dolor lumbar es muy indicativo
                            "severity": "high"
                        }
                    ]
                }
            }
        }
    
    def load_data(self, data: Dict[str, Any]) -> None:
        """Load medical data from external source"""
        if data:
            self.symptoms_data.update(data)
    
    def get_symptom_categories(self) -> Dict[str, List[Dict[str, Any]]]:
        """Get all symptom categories with their symptoms"""
        categories = {}
        
        for category_name, category_data in self.symptoms_data.items():
            symptoms = []
            for symptom_key, symptom_data in category_data.items():
                symptoms.append(symptom_data)
            categories[category_name] = symptoms
        
        return categories
    
    def get_symptom_by_name(self, symptom_name: str) -> Dict[str, Any]:
        """Find symptom data by name"""
        symptom_lower = symptom_name.lower().replace(' ', '_')
        
        for category_data in self.symptoms_data.values():
            for symptom_key, symptom_data in category_data.items():
                if (symptom_key.lower() == symptom_lower or 
                    symptom_data['name'].lower() == symptom_name.lower()):
                    return symptom_data
        
        return {}
    
    def get_possible_diagnoses(self, symptoms: List[str]) -> Dict[str, float]:
        """Get possible diagnoses based on symptoms with confidence scores"""
        diagnosis_scores = {}
        
        for symptom_name in symptoms:
            symptom_data = self.get_symptom_by_name(symptom_name)
            if symptom_data:
                symptom_weight = symptom_data.get('weight', 1.0)
                
                for diagnosis in symptom_data.get('diagnoses', []):
                    diagnosis_name = diagnosis['name']
                    confidence = diagnosis['confidence']
                    
                    if diagnosis_name not in diagnosis_scores:
                        diagnosis_scores[diagnosis_name] = 0.0
                    
                    # Weight the confidence by symptom importance
                    weighted_confidence = confidence * symptom_weight
                    diagnosis_scores[diagnosis_name] += weighted_confidence
        
        # Normalize scores
        if diagnosis_scores:
            max_score = max(diagnosis_scores.values())
            diagnosis_scores = {
                name: score / max_score 
                for name, score in diagnosis_scores.items()
            }
        
        return diagnosis_scores
    
    def get_all_symptoms(self) -> List[str]:
        """Get list of all available symptoms"""
        symptoms = []
        
        for category_data in self.symptoms_data.values():
            for symptom_data in category_data.values():
                symptoms.append(symptom_data['name'])
        
        return sorted(symptoms)
    
    def get_all_diagnoses(self) -> List[str]:
        """Get list of all possible diagnoses"""
        diagnoses = set()
        
        for category_data in self.symptoms_data.values():
            for symptom_data in category_data.values():
                for diagnosis in symptom_data.get('diagnoses', []):
                    diagnoses.add(diagnosis['name'])
        
        return sorted(list(diagnoses))