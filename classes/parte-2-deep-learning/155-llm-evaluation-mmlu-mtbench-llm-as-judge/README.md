# Clase 155 — LLM Evaluation: MMLU, MT-Bench, LLM-as-judge, evals propios

> Parte: **2 — Deep Learning** · Fuente: Hendrycks et al. (2021) MMLU + Zheng et al. (2023) MT-Bench + LMSys Arena. ⏱️ Duración estimada: **85 min**.
>
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Evaluar LLMs (propios o terceros) con rigor: benchmarks estándar (**MMLU**, **HumanEval**, **GSM8K**, **MT-Bench**, **LMSys Arena**), **LLM-as-judge** para casos open-ended, y **evals propios** específicos al dominio. Reconocer las trampas (data contamination, reward hacking, leaderboard hacking).

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Correr MMLU con `lm-evaluation-harness` sobre un modelo propio.
- Implementar **LLM-as-judge** con `(prompt, response_A, response_B)` → "cuál es mejor".
- Diseñar **evals custom**: cobertura por tema, casos edge, regresiones.
- Diferenciar **classification metrics** (accuracy on MCQs) de **generation metrics** (BLEU, ROUGE, BERTScore, LLM-judge).
- Reconocer **data contamination** (test set en pretraining) y **leaderboard hacking**.

## 🗺️ Temas

- MMLU: 57 dominios, multiple choice. Standard 2020-2023.
- HumanEval: 164 problemas Python codegen.
- GSM8K: math word problems.
- MT-Bench: 80 multi-turn questions evaluadas por GPT-4 judge.
- LMSys Arena: head-to-head humanos. Standard moderno (ELO ranking).
- LLM-as-judge: usar GPT-4/Claude como evaluador.
- Custom evals: críticos para producción.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Benchmark | Conjunto fijo de preguntas con una regla de corrección. |
| MCQ | Pregunta de opción múltiple; se corrige sin opinión. |
| Juez | Persona o LLM que compara o puntúa respuestas abiertas. |
| Pass@k | Fracción de problemas con al menos una solución correcta entre `k` intentos. |
| Contaminación | Las preguntas del test estaban en los datos de entrenamiento. |
| Elo | Puntaje que sube o baja según el resultado de duelos. |

**Recorrido de la lección:** el problema → la intuición → incertidumbre de un score → juez y sesgo de posición → duelos y Elo → herramientas → práctica.

### 1. El problema

Cambiaste el prompt, el modelo o los pesos. ¿Mejoró? Probar cinco ejemplos y "mirar si suena bien" no responde: las respuestas son abiertas, el azar cambia de una corrida a otra y uno tiende a ver la mejora que esperaba.

### 2. La intuición

Pensá en cómo se evalúa a un cocinero. Hay cosas que se verifican (¿entregó el plato pedido a tiempo?), cosas que requieren un jurado (¿cuál plato es mejor?) y un riesgo: que haya conocido el menú del examen de antemano. En LLMs son, en ese orden, las métricas verificables (MCQ, tests de código, respuesta numérica), el juicio humano o de LLM, y la contaminación.

| Tipo de salida | Cómo se corrige |
|---|---|
| Letra o número único | Comparación exacta (MMLU, GSM8K). |
| Código | Ejecutar tests (HumanEval). |
| Texto libre con referencia | BLEU, ROUGE o BERTScore: miden parecido, no verdad. |
| Texto libre sin referencia | Juez humano o LLM con una rúbrica. |

### 3. Cuánto vale un score: depende de cuántas preguntas

Si acertás 80 de 100, el 80 % es una estimación. Un intervalo aproximado del 95 % es `±1.96·√(p(1−p)/n)`. A mano, con `n = 100`: `√(0.8·0.2/100) = 0.04`, y `1.96·0.04 = 0.078`, es decir ±7.8 puntos.

```python
import numpy as np

n_preguntas = [100, 1000, 14042]        # 14042 = tamaño del test de MMLU
p = 0.80                                # accuracy observada
for n in n_preguntas:
    margen = 1.96 * np.sqrt(p * (1 - p) / n)    # intervalo del 95 %
    print(n, round(100 * margen, 2))
```

| Preguntas | Margen aproximado |
|---|---|
| 100 | ±7.84 puntos |
| 1000 | ±2.48 puntos |
| 14042 | ±0.66 puntos |

![Margen de incertidumbre del 95 por ciento según la cantidad de preguntas de la evaluación](img/margen-eval.svg)

Con 30 o 50 prompts propios, una diferencia de pocos puntos entre dos modelos no permite elegir. Como ambos responden las **mismas** preguntas, mirá además en cuáles difieren: esa comparación pareada es más informativa que restar dos porcentajes.

La fórmula supone preguntas independientes y solo mide el azar del muestreo. No dice nada sobre si las preguntas representan tu uso ni sobre contaminación.

`Pass@k` también depende de los intentos: si un problema se resuelve con probabilidad 0.3 por intento y los intentos fueran independientes, con 5 sería `1 − 0.7⁵ ≈ 0.83`. Por eso no compares un pass@1 con un pass@10.

### 4. El juez también se equivoca: sesgo de posición

Un juez LLM puede favorecer la respuesta que ve primero. La siguiente es una **simulación** (no un modelo real): cada par tiene una diferencia de calidad, el juez le suma ruido y además regala una ventaja a la primera posición.

```python
import numpy as np

rng = np.random.default_rng(0)
calidad = rng.normal(0, 1, 2000)        # > 0: la respuesta A es realmente mejor
ruido = rng.normal(0, 1, (2, 2000))     # el juez no es determinista
sesgo = 0.6                             # ventaja que regala a la primera posición

gana_a_primero = calidad + sesgo + ruido[0] > 0    # A se muestra primero
gana_a_segundo = calidad - sesgo + ruido[1] > 0    # A se muestra segundo

print("A gana mostrada primero:", gana_a_primero.mean().round(3))
print("A gana mostrada segunda:", gana_a_segundo.mean().round(3))

acuerdo = gana_a_primero == gana_a_segundo
print("veredictos que se mantienen al invertir:", acuerdo.mean().round(3))
print("A / B / empate:", (acuerdo & gana_a_primero).mean().round(3),
      (acuerdo & ~gana_a_primero).mean().round(3), (~acuerdo).mean().round(3))
```

En la simulación, la respuesta A gana el **66 %** de las veces mostrada primero y el **33.8 %** mostrada segunda. Solo el 58.6 % de los veredictos se mantiene al invertir el orden.

La corrección práctica es preguntar **en los dos órdenes** y aceptar un ganador solo si coincide; si no, empate. Acá queda 29.2 % para A, 29.4 % para B y 41.4 % de empates: la asimetría desaparece, a cambio de más llamadas y más empates.

![Proporción de victorias de A según su posición y resultado al combinar los dos órdenes](img/sesgo-posicion.svg)

Invertir el orden no corrige otros sesgos, como la preferencia por respuestas largas o por el estilo del propio modelo juez. Antes de confiar, etiquetá a mano una muestra y medí cuánto coincide el juez con vos.

Una llamada a un juez se ve así (requiere una API o un modelo local; no se ejecutó):

```text
PROMPT DEL JUEZ
Pregunta: {pregunta}
Respuesta 1: {r1}
Respuesta 2: {r2}
Criterios: corrección, completitud y apego a la instrucción.
La longitud por sí sola no suma ni resta.
Devolvé JSON: {"razon": "...", "ganador": "1" | "2" | "empate"}
```

### 5. Muchos duelos: puntajes tipo Elo

Cuando hay varios modelos y votos de a pares, se resumen en un puntaje. En Elo, primero se calcula cuánto se **esperaba** que ganara A: `1 / (1 + 10^((R_B − R_A)/400))`. Con 1500 contra 1400 es 0.64. Después se corrige según la sorpresa.

```python
def actualizar_elo(r_a, r_b, resultado_a, k=32):
    esperado_a = 1 / (1 + 10 ** ((r_b - r_a) / 400))
    cambio = k * (resultado_a - esperado_a)     # sorpresa = resultado - esperado
    return round(float(esperado_a), 3), round(r_a + cambio, 1), round(r_b - cambio, 1)

print(actualizar_elo(1500, 1400, 1))    # gana el favorito
print(actualizar_elo(1500, 1400, 0))    # gana el que tenía menos puntos
```

Si gana el favorito, se mueven 11.5 puntos; si pierde, 20.5. El modelo Bradley-Terry, emparentado con Elo, se ajusta sobre todos los votos juntos y así no depende del orden en que llegaron.

### 6. Benchmarks públicos y evals propios

Con `lm-evaluation-harness` se corre un benchmark desde la terminal (requiere instalar la librería, descargar el modelo y los datos, y en la práctica una GPU; no se ejecutó):

```text
lm_eval --model hf --model_args pretrained=mistralai/Mistral-7B-v0.1 \
        --tasks mmlu --num_fewshot 5 --batch_size auto
```

Para comparar con un número publicado tienen que coincidir plantilla de prompt, ejemplos few-shot y forma de extraer la respuesta. Un benchmark público orienta la preselección; la decisión se toma con **tu** eval: casos reales, casos difíciles y errores que ya ocurrieron, cada uno con criterio de aceptación, versionados junto al código.

### 7. Diagnóstico y puente

| Señal | Qué revisar |
|---|---|
| Score alto en público, pobre en uso real | Contaminación o tarea distinta de la tuya. |
| El ganador cambia entre corridas | Pocos ejemplos, temperatura del juez, diferencias dentro del margen. |
| El juez prefiere siempre lo largo | Rúbrica y revisión humana de una muestra. |
| El eval sube y las quejas no bajan | El eval no cubre las fallas que importan. |

**Cuándo usar un juez LLM:** salidas abiertas, muchos casos y una rúbrica clara. **Cuándo no:** si existe una verificación exacta (un test, un número), usala; es más barata y reproducible.

En la **clase 156** se cambia de tema: autoencoders, redes que se evalúan comparando su salida con su propia entrada.

### Practicá antes de los ejercicios

1. Un modelo acierta 40 de 50. ¿El margen es mayor o menor que con 100 preguntas?
2. Con dos modelos de 1500 puntos, ¿cuánto sube el ganador con `k = 32`?
3. El juez elige "primera" al evaluar (A, B) y también "primera" al evaluar (B, A). ¿Qué registrás?
4. ¿Por qué no conviene ajustar el prompt mirando siempre el mismo eval final?

**Respuestas**

1. Mayor: con la mitad de preguntas crece en un factor `√2`.
2. El esperado es 0.5, así que sube `32 · 0.5 = 16`.
3. Empate (o inconsistencia): el veredicto siguió a la posición.
4. Terminás optimizando para esos casos; reservá un conjunto que no uses para decidir cambios.

### Ideas para llevarte

- Un score sin tamaño de muestra está incompleto.
- Si se puede verificar de forma exacta, no uses un juez.
- Al juez se le pregunta en los dos órdenes y se lo audita con etiquetas humanas.
- Los benchmarks públicos preseleccionan; tu eval decide.

## 📖 Definiciones y características

- **MMLU**: 15k MCQs, 57 categorías. Score 0-100.
- **MT-Bench**: 80 prompts multi-turno; GPT-4 score 1-10 cada respuesta.
- **LMSys Arena**: humanos votan A vs B; ranking tipo Elo (calculado con un modelo Bradley-Terry).
- **Pass@k**: codegen — % de problemas resueltos en k intentos.
- **LLM-as-judge**: criterios estructurados, comparison pairs.
- **Data contamination**: el modelo memorizó el test → metrics infladas.

## 📂 Dataset / recursos

- HuggingFace: lm-eval-harness, HELM, lighteval.
- Modelo a evaluar: cualquier LLM open o API.
- Librerías: `lm-evaluation-harness`, `inspect_ai`, `promptfoo`.

## 🧪 Ejercicios

1. **MMLU con lm-eval-harness**: `lm_eval --model hf --model_args pretrained=mistralai/Mistral-7B-v0.1 --tasks mmlu --num_fewshot 5`. Reportar score.
2. **HumanEval**: code generation, pass@1.
3. **MT-Bench**: usar GPT-4 / Claude como judge. Reportar score promedio.
4. **LLM-as-judge propio**: 20 pairs (model_A vs model_B); judge devuelve A/B/tie + reasoning.
5. **Custom eval**: 50 prompts específicos a tu use case + criterios de aceptación.

## 📝 Homework verificable

Evaluar 2 modelos (e.g., Mistral 7B vs Llama 3 8B) en una tarea propia:

1. 30 prompts específicos al dominio.
2. Generar respuestas con ambos.
3. LLM-as-judge (Claude o GPT-4) comparando.
4. Reportar win rate de cada uno.

**Criterio de aceptación**: judge entrega resultado consistente (inter-rater agreement > 0.7 entre 2 ejecuciones).

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| MMLU score muy alto sospechoso | Posible data contamination. **Fix**: verificar fechas y dataset overlap. |
| LLM-as-judge sesgado por longitud | Tiende a preferir respuestas largas. **Fix**: instruir explícito "no penalices brevedad". |
| LLM-judge sesgado por orden A/B | Si A siempre se evalúa primero, sesgo. **Fix**: shuffle. |
| Eval gameable | Optimizar en el test → degrada producción. **Fix**: hold-out eval + monitoring continuo. |
| GPU OOM con `lm-eval` | Modelo grande. **Fix**: `--batch_size auto:1` y quantization. |

## ❓ Preguntas frecuentes

**❓ MMLU sigue siendo válido en 2026?**

Sí pero saturado — top modelos > 88 %. Mejores: **MMLU-Pro**, **GPQA**, **BBH**, **MATH**.

**❓ LMSys Arena reliable?**

Sí, gold standard humano. Caro (necesita usuarios). Para producción usar como ground truth.

**❓ LLM-as-judge confiable?**

GPT-4 / Claude como judge coinciden con humanos en ~85 % de los casos en MT-Bench. Bias conocidos (length, position). Mitigar con prompts cuidadosos.

**❓ Evals para agentes?**

**SWE-Bench** (coding), **τ-Bench** (tool use), **AgentBench**. Custom para tu workflow.

**❓ Eval continuo en producción?**

Sample logs → LLM-as-judge daily → alertar si win-rate baja vs baseline.

## 🔗 Referencias

- Hendrycks et al. (2021), *MMLU*, ICLR.
- Zheng et al. (2023), *Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena*, NeurIPS.
- [LM Evaluation Harness](https://github.com/EleutherAI/lm-evaluation-harness).
- [LMSys Arena](https://chat.lmsys.org/).
- [Inspect AI](https://inspect.ai-safety-institute.org.uk/) — UK AISI eval framework.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-155-llm-evaluation-mmlu-mtbench-llm-as-judge-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-155-llm-evaluation-mmlu-mtbench-llm-as-judge-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 156 — Autoencoders: undercomplete, stacked, denoising, sparse](../156-autoencoders-undercomplete-stacked-denoising-sparse/README.md)
