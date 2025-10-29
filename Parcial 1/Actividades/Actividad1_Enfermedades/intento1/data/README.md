# Archivos de datos médicos

Esta carpeta contiene los datos médicos utilizados por el sistema de diagnóstico UTI.

## Formato de datos

Los archivos deben estar en formato JSON con la siguiente estructura:

```json
{
  "categoria_sintomas": {
    "nombre_sintoma": {
      "name": "Nombre del síntoma",
      "severity": "low|medium|high",
      "frequency": 0.5,
      "weight": 1.0,
      "diagnoses": [
        {
          "name": "Nombre del diagnóstico",
          "confidence": 0.8,
          "severity": "medium",
          "treatment": "Tratamiento recomendado"
        }
      ]
    }
  }
}
```

Para usar datos personalizados, coloca tu archivo JSON en esta carpeta y especifica la ruta al ejecutar el sistema.