# Sistema de Confiabilidad Diagnóstica

## Metodología de Cálculo de Confianza

### Componentes del Sistema

#### 1. **Confianza Base (Base Confidence)**
Valor entre 0.0 y 1.0 que representa qué tan específico es un síntoma para un diagnóstico particular.

**Ejemplos basados en literatura médica:**
- Disuria → Cistitis Aguda: 0.75 (75%)
- Fiebre → Pielonefritis Aguda: 0.85 (85%)
- Dolor Lumbar → Pielonefritis Aguda: 0.85 (85%)

#### 2. **Peso del Síntoma (Symptom Weight)**
Factor que indica la importancia diagnóstica del síntoma.

**Escala de pesos:**
- 1.0-2.0: Síntomas comunes, menos específicos
- 2.1-3.0: Síntomas importantes, moderadamente específicos
- 3.1-4.0: Síntomas críticos, altamente específicos

**Ejemplos:**
- Disuria: 2.0 (común en ITU)
- Fiebre: 3.5 (indica infección sistémica)
- Escalofríos: 3.0 (indica posible bacteremia)

#### 3. **Frecuencia del Síntoma (Symptom Frequency)**
Probabilidad de que el síntoma aparezca en la condición.

**Basado en estudios médicos:**
- Disuria en ITU: 0.85 (85% de casos)
- Fiebre en Pielonefritis: 0.65 (65% de casos)
- Dolor Lumbar en Pielonefritis: 0.70 (70% de casos)

### Fórmula de Cálculo

#### Paso 1: Confianza Ponderada
```
Confianza_Ponderada = Base_Confidence × Symptom_Weight × Symptom_Frequency
```

**Ejemplo con Disuria → Cistitis:**
```
0.75 × 2.0 × 0.85 = 1.275
```

#### Paso 2: Acumulación para Múltiples Síntomas
Si varios síntomas apoyan el mismo diagnóstico, se suman las confianzas ponderadas.

**Ejemplo con Disuria + Fiebre → Pielonefritis:**
```
Disuria: 0.45 × 2.0 × 0.85 = 0.765
Fiebre: 0.85 × 3.5 × 0.65 = 1.934
Total: 0.765 + 1.934 = 2.699
```

#### Paso 3: Rendimientos Decrecientes
Para múltiples síntomas, se aplica un multiplicador de rendimientos decrecientes:

```
Multiplicador = 1 + 0.3 × (número_síntomas - 1)
Confianza_Ajustada = Confianza_Total × Multiplicador
```

**Para 2 síntomas:**
```
Multiplicador = 1 + 0.3 × (2-1) = 1.3
Confianza_Ajustada = 2.699 × 1.3 = 3.509
```

#### Paso 4: Limitación Realista
La confianza se limita a máximo 95% para mantener realismo médico:

```
Confianza_Final = min(Confianza_Ajustada, 0.95)
```

## Justificación Médica

### Valores de Confianza Base

**Cistitis Aguda:**
- Disuria: 75% - Síntoma cardinal de cistitis
- Hematuria: 80% - Muy específica cuando está presente

**Pielonefritis Aguda:**
- Fiebre: 85% - Indica infección ascendente al riñón
- Dolor Lumbar: 85% - Específico de afectación renal
- Escalofríos: 80% - Sugiere bacteremia

**Urosepsis:**
- Fiebre: 60% - Puede estar presente pero menos específica
- Escalofríos: 70% - Más específica para sepsis

### Pesos de Síntomas

**Justificación de pesos altos (3.0+):**
- **Fiebre (3.5)**: Indica progresión sistémica, requiere atención urgente
- **Escalofríos (3.0)**: Sugiere bacteremia, signo de alarma

**Justificación de pesos moderados (2.0-3.0):**
- **Dolor Lumbar (2.8)**: Específico de pielonefritis
- **Hematuria (2.2)**: Significativa pero puede tener otras causas
- **Disuria (2.0)**: Común pero fundamental en ITU

### Frecuencias

Basadas en estudios epidemiológicos:
- **Disuria**: 85% en ITU no complicadas
- **Dolor Lumbar**: 70% en pielonefritis
- **Fiebre**: 65% en pielonefritis aguda
- **Escalofríos**: 45% en pielonefritis con bacteremia
- **Hematuria**: 35% en ITU en general

## Limitaciones del Sistema

1. **Simplificación**: El sistema no considera:
   - Edad del paciente
   - Sexo
   - Comorbilidades
   - Duración de síntomas

2. **Valores Estimados**: Algunos valores se basan en literatura general, no en estudios específicos de ITU.

3. **Interacciones**: No modela interacciones complejas entre síntomas.

4. **Contexto Clínico**: No considera factores como embarazo, inmunosupresión, etc.

## Recomendaciones para Mejoras

1. **Validación Clínica**: Comparar con bases de datos reales de diagnóstico.
2. **Machine Learning**: Entrenar con datos clínicos reales.
3. **Factores Demográficos**: Incluir edad, sexo, antecedentes.
4. **Síntomas Adicionales**: Expandir la base de conocimiento.
5. **Validación Externa**: Comparar con guías clínicas establecidas.

---

**Nota**: Este sistema es para fines educativos y demostración de algoritmos. No debe usarse para diagnóstico médico real.