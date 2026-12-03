# Clase 154 — Agentes: tool use, ReAct, multi-agent

> Parte: **2 — Deep Learning** · Fuente: Yao et al. (2023) ReAct + Schick et al. (2023) Toolformer + Anthropic agent patterns (2024). ⏱️ Duración estimada: **95 min**.
>
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Construir **agentes con LLMs**: el LLM **planifica**, **invoca tools** (funciones, MCP servers, APIs), **observa** los resultados y **decide el siguiente paso**. Cubrir el paradigma **ReAct** (Reasoning + Acting), tool use moderno (function calling structured), y patrones **multi-agent** (workflows, swarms, supervisores).

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Definir tools con JSON schema; pasar a la API del LLM.
- Implementar loop ReAct manual: prompt → LLM → tool call → execute → observation → prompt.
- Usar **LangGraph** o **AutoGen** o **CrewAI** para orquestar multi-agent.
- Diseñar **patrones**: workflow (lineal), router (decide ruta), evaluator-optimizer (loop con auto-crítica).
- Reconocer cuándo NO usar agentes (tareas determinísticas → workflow simple; agentes solo si hace falta razonamiento dinámico).

## 🗺️ Temas

- Tool use con OpenAI/Anthropic function calling.
- ReAct prompt template.
- Loops: while LLM produces tool_call, execute and feed observation.
- LangGraph: state machines para agentes.
- AutoGen / CrewAI: multi-agent frameworks.
- Patrones (Anthropic 2024): prompt chaining, routing, parallelization, orchestrator-workers, evaluator-optimizer.
- Token cost: agentes con loops pueden gastar mucho.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Agente | Un LLM que decide, en un loop, qué herramienta usar y cuándo terminar. |
| Workflow | Secuencia de pasos que definís vos en el código. |
| Observación | Resultado que devuelve una herramienta y vuelve al modelo. |
| ReAct | Alternar razonamiento, acción y observación. |
| `max_iterations` | Tope de vueltas del loop. |

**Recorrido de la lección:** el problema → la intuición → una traza a mano → el loop en código → las fallas → costo y fiabilidad → patrones → práctica.

### 1. El problema

Un LLM por sí solo genera texto. No consulta tu base ni ejecuta cálculos, y muchas tareas requieren varios pasos en los que el siguiente depende de lo que se encontró antes.

### 2. La intuición

Pensá en alguien resolviendo un pedido con un teléfono y una calculadora: piensa qué le falta, hace una consulta, lee la respuesta y decide qué hacer. El LLM pone la decisión; **tu programa** hace las acciones y fija los límites.

![Ciclo de razonamiento, acción y observación con salida y tope de vueltas](img/loop.svg)

### 3. Una traza a mano

Pregunta: *¿cuánto cuestan 3 teclados con un 10 % de descuento?*

1. **Pensamiento:** falta el precio. **Acción:** `precio(teclado)`.
2. **Observación:** `40`.
3. **Pensamiento:** hay que calcular. **Acción:** `total(40, 3, 10)`.
4. **Observación:** `108`, porque `40 × 3 × 0.9 = 108`.
5. **Respuesta final:** 108.

### 4. El loop en código

Para que corra sin API, un **modelo simulado** con reglas fijas ocupa el lugar del LLM. El loop, la validación y los límites son la parte que escribirías también con un modelo real.

```python
import json

PRECIOS = {"teclado": 40, "monitor": 150}

def precio(producto):
    return PRECIOS[producto]

def total(unitario, cantidad, descuento):
    return round(unitario * cantidad * (1 - descuento / 100), 2)

HERRAMIENTAS = {"precio": precio, "total": total}      # lista cerrada de lo permitido

def modelo_simulado(historial):
    vistos = [m for m in historial if m.get("rol") == "observacion"]
    if not vistos:
        return {"herramienta": "precio", "argumentos": {"producto": "teclado"}}
    if len(vistos) == 1:
        unitario = json.loads(vistos[0].get("texto"))
        return {"herramienta": "total",
                "argumentos": {"unitario": unitario, "cantidad": 3, "descuento": 10}}
    return {"final": f"El total es {vistos[-1].get('texto')}"}

def agente(modelo, pregunta, max_iteraciones=5):
    historial = [{"rol": "usuario", "texto": pregunta}]
    hechas = set()
    for vuelta in range(1, max_iteraciones + 1):
        decision = modelo(historial)
        if "final" in decision:
            return decision.get("final"), vuelta
        nombre, args = decision.get("herramienta"), decision.get("argumentos")
        firma = (nombre, json.dumps(args, sort_keys=True))
        funcion = HERRAMIENTAS.get(nombre)
        if firma in hechas:
            salida = "error: esa llamada ya se hizo; probá otra cosa"
        elif funcion is None:
            salida = "error: herramienta no disponible"
        else:
            try:
                salida = json.dumps(funcion(**args))
            except Exception as exc:                # el error vuelve como observación
                salida = f"error: {type(exc).__name__}"
        hechas.add(firma)
        print(vuelta, nombre, args, "->", salida)
        historial.append({"rol": "observacion", "texto": salida})
    return "sin respuesta: se alcanzó el tope", max_iteraciones

print(agente(modelo_simulado, "3 teclados con 10 % de descuento"))
```

La tupla final indica la respuesta y en qué vuelta se obtuvo: dar la respuesta también consume una llamada al modelo.

### 5. Cuando sale mal

Un modelo que insiste con un producto inexistente muestra para qué sirven las defensas:

```python
def modelo_terco(historial):
    return {"herramienta": "precio", "argumentos": {"producto": "silla"}}

print(agente(modelo_terco, "precio de una silla", max_iteraciones=3))
```

Primero recibe `KeyError`; después, el aviso de repetición, y al final el tope lo detiene. Una repetición idéntica no siempre es un error (consultar el estado de un trabajo, por ejemplo), así que ajustá esa regla a cada herramienta.

Con un LLM real, el modelo devuelve una llamada estructurada y vos respondés con su resultado. La forma exacta de los mensajes depende del proveedor (esquema ilustrativo, no ejecutado):

```text
respuesta = llm(mensajes, tools=esquemas)
mientras respuesta pida herramientas y queden vueltas:
    para cada pedido: validar, autorizar, ejecutar
    agregar a mensajes el pedido y su resultado (con su identificador)
    respuesta = llm(mensajes, tools=esquemas)
```

### 6. Costo y fiabilidad

Cada vuelta suele reenviar todo el historial. Supongamos 500 tokens iniciales, 300 más por vuelta, y que cada paso sale bien el 95 % de las veces, de forma independiente.

```python
import numpy as np

for vueltas in (1, 5, 10, 20):
    entrada = int(np.sum(500 + 300 * np.arange(vueltas)))
    exito = 0.95 ** vueltas
    print(vueltas, "vueltas:", entrada, "tokens de entrada, éxito", round(float(exito), 3))
```

![Tokens de entrada acumulados y probabilidad de éxito según las vueltas](img/costo.svg)

Los supuestos son inventados para ver la forma: el costo crece más rápido que las vueltas y la fiabilidad se multiplica hacia abajo. Un agente real puede corregirse, pero también equivocarse en cadena. El caché de prompts, si tu proveedor lo ofrece, puede abaratar la parte repetida.

### 7. Patrones, cuándo usarlos y puente

| Patrón | Cómo se decide el camino | Ejemplo |
|---|---|---|
| Encadenado | Fijo en tu código | Resumir y después traducir. |
| Router | Un clasificador elige la rama | Soporte técnico o facturación. |
| Paralelo | Tu código reparte | Revisar varios documentos. |
| Orquestador y trabajadores | Un LLM reparte subtareas | Investigación abierta. |
| Evaluador y optimizador | Un LLM critica y otro corrige | Redacción con criterios claros. |
| Agente | El LLM en cada vuelta | Depurar un fallo desconocido. |

Empezá por lo más simple. Si los pasos son fijos, un workflow es más barato, predecible y fácil de probar. Varios agentes agregan coordinación y costo: justificá cada uno con una medición.

Por seguridad: permisos mínimos, aprobación humana para acciones irreversibles, y lo que devuelven las herramientas se trata como datos, no como órdenes.

| Señal | Qué revisar |
|---|---|
| Repite llamadas | La observación no le explica qué falló. |
| Elige mal la herramienta | Descripciones superpuestas. |
| Declara éxito sin lograrlo | Verificá el resultado con código. |
| Costo disparado | Historial, tope de vueltas y presupuesto. |

En la **clase 155** vas a ver cómo evaluar modelos; en agentes conviene medir además la tarea completada, las vueltas y el costo.

### Practicá antes de los ejercicios

1. Con 90 % de éxito por paso e independencia, ¿cuánto hay en 3 pasos?
2. ¿Qué hacer si una herramienta lanza una excepción?
3. ¿Agente o workflow para un reporte con los mismos cinco pasos cada lunes?
4. ¿Alcanza `max_iteraciones` para controlar el gasto?

**Respuestas**

1. `0.9³ = 0.729`.
2. Devolver un error informativo como observación, sin filtrar secretos.
3. Workflow.
4. No: cada vuelta puede ser enorme; sumá un presupuesto de tokens o de dinero.

### Ideas para llevarte

- El agente es un loop; los límites los pone tu programa.
- Los errores son información para el siguiente paso.
- Más autonomía suele significar más costo y más puntos de falla.
- Registrá cada llamada para poder reconstruir qué pasó.

## 📖 Definiciones y características

- **Tool**: función con schema + descripción que el LLM puede invocar.
- **Function calling**: el LLM devuelve structured `{tool_name, arguments}` en lugar de texto.
- **ReAct**: prompt template `Thought → Action → Observation → Thought → ...`.
- **Agent**: LLM en loop con tools y memoria de pasos previos.
- **Supervisor pattern**: 1 LLM coordina varios sub-agents.
- **Token bound**: agentes pueden hacer N iteraciones; siempre poner max_iterations.

## 📂 Dataset / recursos

- Anthropic Claude API o OpenAI API (function calling).
- Librerías: `anthropic`, `openai`, `langgraph`, `crewai`, `autogen`.

## 🧪 Ejercicios

1. **Tool básico**: definir `weather(city)` y `search(query)` tools en Claude API. Pedirle que use ambos.
2. **ReAct loop manual**: implementar el loop sin librería, en Python puro.
3. **LangGraph**: definir un grafo: `router → tool → evaluator → end`. Compilar y ejecutar.
4. **Multi-agent (CrewAI)**: 3 agents (researcher, writer, editor) para producir un blog post.
5. **Evaluator-optimizer**: agent que escribe + agent que critica + loop hasta `approved=True`.

## 📝 Homework verificable

Agente de investigación con tools:

1. Tools: `web_search`, `fetch_url`, `extract_text`, `save_note`.
2. Prompt: "investigá X y produce un resumen de 200 palabras citando fuentes".
3. Loop ReAct hasta produce el resumen.
4. Reportar # de iteraciones, # de tool calls, costo en tokens.

**Criterio de aceptación**: resumen producido con ≥ 3 fuentes citadas; max_iterations no excedido.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Loop infinito | LLM repite mismas tool calls. **Fix**: max_iterations, detección de loops. |
| Tool falla, LLM no maneja | **Fix**: pasar el error como observation. |
| Costo explota | Agentes son caros. **Fix**: usar Haiku/GPT-mini para iteraciones, GPT-4/Claude solo para decisiones críticas. |
| Tool schema mal | LLM no llama. **Fix**: descriptions claras, schema válido. |
| Output no estructurado | **Fix**: forzar JSON schema en respuesta final. |

## ❓ Preguntas frecuentes

**❓ Agentes vs workflows simples?**

Workflow simple si la secuencia es fija. Agente cuando el path depende del input. Anthropic recomienda: **empieza simple, agregá agentic complexity solo cuando justifica**.

**❓ LangGraph vs CrewAI vs AutoGen?**

- LangGraph: state machines explícitos, control fino.
- CrewAI: roles + delegation, fácil para multi-agent estilo "team".
- AutoGen: conversaciones entre agents, research-oriented.

**❓ MCP en agentes?**

Sí — los MCP servers son una fuente de tools estándar. Combinar MCP + agente.

**❓ Eval de agentes?**

Difícil. **AgentBench**, **τ-Bench**, **SWE-Bench** (coding). Para custom: LLM-as-judge + human spot check.

**❓ Memoria persistent?**

Vector DB + tool `recall(query)`. O frameworks como **mem0**.

## 🔗 Referencias

- Yao et al. (2023), *ReAct: Synergizing Reasoning and Acting*, ICLR.
- Schick et al. (2023), *Toolformer*, NeurIPS.
- Anthropic (2024), *Building Effective Agents* — patterns guide.
- [LangGraph docs](https://langchain-ai.github.io/langgraph/), [CrewAI](https://www.crewai.com/), [AutoGen](https://microsoft.github.io/autogen/).

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-154-agentes-tool-use-react-multi-agent-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-154-agentes-tool-use-react-multi-agent-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 155 — LLM Evaluation: MMLU, MT-Bench, LLM-as-judge, evals propios](../155-llm-evaluation-mmlu-mtbench-llm-as-judge/README.md)
