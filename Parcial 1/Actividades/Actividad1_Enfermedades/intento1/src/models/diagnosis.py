"""
Diagnosis model for UTI diagnostic system
"""

from typing import List, Dict, Any, Optional
from datetime import datetime
from .symptom import Symptom


class Diagnosis:
    """Represents a medical diagnosis"""
    
    def __init__(self, name: str, confidence: float = 0.0, 
                 severity: str = "medium", treatment: Optional[str] = None):
        """
        Initialize a diagnosis
        
        Args:
            name: Name of the diagnosis
            confidence: Confidence level (0.0 to 1.0)
            severity: Severity level (low, medium, high, critical)
            treatment: Recommended treatment
        """
        self.name = name.strip()
        self.confidence = max(0.0, min(1.0, confidence))
        self.severity = severity
        self.treatment = treatment
        self.supporting_symptoms: List[Symptom] = []
        self.timestamp = datetime.now()
    
    def add_supporting_symptom(self, symptom: Symptom) -> None:
        """Add a symptom that supports this diagnosis"""
        if symptom not in self.supporting_symptoms:
            self.supporting_symptoms.append(symptom)
    
    def get_confidence_percentage(self) -> str:
        """Get confidence as percentage string"""
        return f"{self.confidence * 100:.1f}%"
    
    def __str__(self) -> str:
        return f"{self.name} - Confianza: {self.get_confidence_percentage()}"
    
    def __repr__(self) -> str:
        return f"Diagnosis(name='{self.name}', confidence={self.confidence})"
    
    def __eq__(self, other) -> bool:
        if not isinstance(other, Diagnosis):
            return False
        return self.name.lower() == other.name.lower()
    
    def __hash__(self) -> int:
        return hash(self.name.lower())
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert diagnosis to dictionary"""
        return {
            'name': self.name,
            'confidence': self.confidence,
            'severity': self.severity,
            'treatment': self.treatment,
            'supporting_symptoms': [symptom.to_dict() for symptom in self.supporting_symptoms],
            'timestamp': self.timestamp.isoformat()
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Diagnosis':
        """Create diagnosis from dictionary"""
        diagnosis = cls(
            name=data['name'],
            confidence=data.get('confidence', 0.0),
            severity=data.get('severity', 'medium'),
            treatment=data.get('treatment')
        )
        
        # Add supporting symptoms
        for symptom_data in data.get('supporting_symptoms', []):
            symptom = Symptom.from_dict(symptom_data)
            diagnosis.add_supporting_symptom(symptom)
        
        return diagnosis