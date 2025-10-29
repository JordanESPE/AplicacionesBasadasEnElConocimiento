# UTI Diagnostic Search Tree System

## Descripción

Este proyecto implementa un sistema de diagnóstico para infecciones del tracto urinario (ITU) utilizando árboles de búsqueda con algoritmos DFS (Depth-First Search) y BFS (Breadth-First Search).

## Características

- 🔍 **Algoritmos de búsqueda**: Implementación de DFS y BFS para diagnóstico médico
- 🌳 **Estructura de árbol**: Representación jerárquica de síntomas y diagnósticos
- 🏥 **Base de conocimiento médico**: Información detallada sobre síntomas UTI y diagnósticos
- ⚡ **Comparación de algoritmos**: Análisis de rendimiento entre DFS y BFS
- 📊 **Métricas detalladas**: Estadísticas de búsqueda y confianza diagnóstica
- 🎨 **Interfaz gráfica**: Visualización animada de los algoritmos de búsqueda con tkinter
- 🎬 **Animación en tiempo real**: Ve cómo DFS y BFS recorren el árbol paso a paso

## Estructura del Proyecto

```
intento1/
├── src/
│   ├── models/
│   │   ├── symptom.py          # Modelo de síntoma
│   │   ├── diagnosis.py        # Modelo de diagnóstico  
│   │   └── search_tree.py      # Implementación del árbol de búsqueda
│   ├── algorithms/
│   │   ├── dfs_search.py       # Algoritmo DFS
│   │   └── bfs_search.py       # Algoritmo BFS
│   ├── utils/
│   │   ├── medical_knowledge.py # Base de conocimiento médico
│   │   └── data_loader.py      # Cargador de datos
│   └── diagnostic_engine.py    # Motor de diagnóstico principal
├── data/                       # Datos médicos
├── tests/                     # Pruebas unitarias
├── main.py                    # Punto de entrada principal (consola)
├── gui_visualization.py       # Interfaz gráfica con visualización animada
└── README.md                  # Esta documentación
```

## Instalación y Ejecución

### Prerrequisitos

- Python 3.8 o superior
- pip (gestor de paquetes de Python)

### Instalación

1. Clona o descarga este repositorio
2. Navega al directorio del proyecto:
   ```bash
   cd intento1
   ```
3. (Opcional) Crea un entorno virtual:
   ```bash
   python -m venv venv
   venv\Scripts\activate  # En Windows
   # o
   source venv/bin/activate  # En Linux/Mac
   ```

### Ejecución

Tienes dos opciones para ejecutar el sistema:

#### 1. Versión de consola:
```bash
python main.py
```

#### 2. Interfaz gráfica (recomendado):
```bash
python gui_visualization.py
```

#### 3. Demo simplificado:
```bash
python demo_simple.py
```

La interfaz gráfica te permite:
- Visualizar el árbol de síntomas gráficamente en layout vertical
- Ver la animación de los algoritmos DFS y BFS en tiempo real
- Nodos más grandes con texto completo visible
- Comparar visualmente ambos algoritmos
- Ajustar la velocidad de animación
- Conexiones con flechas que muestran la dirección del flujo

## Uso del Sistema

### Versión de Consola
1. **Inicio**: El sistema te mostrará un mensaje de bienvenida
2. **Ingreso de síntomas**: Introduce los síntomas separados por comas
3. **Diagnóstico**: El sistema ejecutará tanto DFS como BFS y mostrará:
   - Resultados del diagnóstico con cada algoritmo
   - Nivel de confianza de cada diagnóstico
   - Estadísticas de rendimiento
   - Comparación entre algoritmos

### Interfaz Gráfica (GUI)
1. **Inicio**: Se abre una ventana con la visualización del árbol
2. **Ingreso de síntomas**: Escribe los síntomas en el campo de texto
3. **Selección de algoritmo**: Haz clic en "Búsqueda DFS" o "Búsqueda BFS"
4. **Visualización**: Observa cómo el algoritmo recorre el árbol:
   - Los nodos se colorean según su estado (visitando, visitado, encontrado)
   - La velocidad de animación es ajustable
   - Se muestra información detallada en tiempo real
5. **Resultados**: Al finalizar se muestran los diagnósticos encontrados

### Ejemplo de Uso

```
=== Sistema de Diagnóstico de Infección de Vías Urinarias ===
Bienvenido al sistema de diagnóstico UTI
Ingrese los síntomas del paciente (separados por comas):

Síntomas (o 'salir' para terminar): disuria, fiebre, dolor lumbar

Analizando síntomas: ['disuria', 'fiebre', 'dolor lumbar']

--- Diagnóstico usando DFS ---
Diagnóstico principal: Pielonefritis aguda
Confianza: 92%
Síntomas que lo apoyan: disuria, fiebre, dolor lumbar

--- Diagnóstico usando BFS ---
Diagnóstico principal: Pielonefritis aguda  
Confianza: 92%
Síntomas que lo apoyan: disuria, fiebre, dolor lumbar
```

## Algoritmos Implementados

### DFS (Depth-First Search)
- **Ventajas**: Explora profundamente cada rama antes de retroceder
- **Ideal para**: Diagnósticos complejos que requieren análisis detallado
- **Características**: Menor uso de memoria, puede encontrar soluciones más específicas

### BFS (Breadth-First Search)  
- **Ventajas**: Explora nivel por nivel, encuentra el camino más corto
- **Ideal para**: Diagnósticos rápidos y sistemáticos
- **Características**: Encuentra diagnósticos con menor número de pasos

## Base de Conocimiento Médico

El sistema incluye conocimiento sobre:

### Síntomas Principales (Versión Simplificada)
- **Disuria** (dolor al orinar)
- **Hematuria** (sangre en orina)  
- **Fiebre** (temperatura elevada)
- **Escalofríos** 
- **Dolor Lumbar**

### Diagnósticos Posibles (Versión Simplificada)
- **Cistitis Aguda** - Infección de la vejiga
- **Cistitis Hemorrágica** - Cistitis con sangrado
- **Pielonefritis Aguda** - Infección renal
- **Urosepsis** - Infección urinaria sistémica grave

## Desarrollo y Contribución

### Agregar Nuevos Síntomas

Para agregar nuevos síntomas, modifica el archivo `src/utils/medical_knowledge.py`:

```python
"nuevo_sintoma": {
    "name": "Nombre del síntoma",
    "severity": "low|medium|high",
    "frequency": 0.0-1.0,  # Frecuencia de aparición
    "weight": 1.0-3.0,     # Peso diagnóstico
    "diagnoses": [
        {
            "name": "Diagnóstico asociado",
            "confidence": 0.0-1.0,
            "severity": "low|medium|high|critical"
            # Nota: NO incluir campo "treatment"
        }
    ]
}
```

### Ejecutar Pruebas

```bash
python -m pytest tests/
```

## Métricas y Análisis

El sistema proporciona las siguientes métricas:

- **Nodos visitados**: Eficiencia del algoritmo
- **Tiempo de ejecución**: Rendimiento temporal
- **Camino de búsqueda**: Pasos seguidos por el algoritmo
- **Confianza diagnóstica**: Nivel de certeza del diagnóstico
- **Tasa de éxito**: Porcentaje de síntomas encontrados

## Limitaciones y Consideraciones

⚠️ **IMPORTANTE**: 
- Este sistema es únicamente para fines educativos y de demostración
- NO debe utilizarse como herramienta de diagnóstico médico real
- El sistema solo detecta posibles enfermedades, NO proporciona tratamientos ni receta medicinas
- Siempre consulta con profesionales médicos cualificados para diagnóstico y tratamiento

### Limitaciones Técnicas
- Base de conocimiento simplificada
- No incluye todos los diagnósticos posibles
- No considera factores como edad, sexo, antecedentes
- Algoritmos básicos sin machine learning

## Licencia

Este proyecto es de código abierto y está disponible bajo la licencia MIT.

## Contacto

Para preguntas, sugerencias o reportar problemas, puedes abrir un issue en el repositorio del proyecto.