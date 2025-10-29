"""
Symptom model for UTI diagnostic system
"""

from typing import Optional, Dict, Any
from datetime import datetime


class Symptom:
    """Represents a medical symptom"""
    
    def __init__(self, name: str, severity: str = "medium", 
                 duration: Optional[str] = None, description: Optional[str] = None):
        """
        Initialize a symptom
        
        Args:
            name: Name of the symptom
            severity: Severity level (low, medium, high)
            duration: Duration of the symptom
            description: Additional description
        """
        self.name = name.strip()
        self.severity = severity
        self.duration = duration
        self.description = description
        self.timestamp = datetime.now()
    
    def __str__(self) -> str:
        return f"{self.name} ({self.severity})"
    
    def __repr__(self) -> str:
        return f"Symptom(name='{self.name}', severity='{self.severity}')"
    
    def __eq__(self, other) -> bool:
        if not isinstance(other, Symptom):
            return False
        return self.name.lower() == other.name.lower()
    
    def __hash__(self) -> int:
        return hash(self.name.lower())
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert symptom to dictionary"""
        return {
            'name': self.name,
            'severity': self.severity,
            'duration': self.duration,
            'description': self.description,
            'timestamp': self.timestamp.isoformat()
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Symptom':
        """Create symptom from dictionary"""
        return cls(
            name=data['name'],
            severity=data.get('severity', 'medium'),
            duration=data.get('duration'),
            description=data.get('description')
        )