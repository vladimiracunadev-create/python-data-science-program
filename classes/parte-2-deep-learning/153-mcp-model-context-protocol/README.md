# Clase 153 — MCP (Model Context Protocol): herramientas y datos para LLMs

> Parte: **2 — Deep Learning** · Fuente: [MCP spec (Anthropic 2024)](https://modelcontextprotocol.io/). ⏱️ Duración estimada: **80 min**.
>
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Aprender **MCP (Model Context Protocol)** — estándar abierto publicado por Anthropic en noviembre 2024 que define **cómo un LLM se conecta a herramientas externas** (filesystems, databases, APIs, search engines, etc.). Antes de MCP, cada framework (LangChain, LlamaIndex, OpenAI plugins) tenía API propia. MCP unifica → portabilidad entre LLMs y clients.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Explicar la arquitectura MCP: **client**, **server**, **resources**, **tools**, **prompts**.
- Conectar MCP servers existentes a Claude Desktop, Cursor, Zed.
- Escribir un **MCP server propio** en Python (con `fastmcp`).
- Diferenciar MCP de tool use clásico de OpenAI / LangChain.
- Usar MCP servers populares: filesystem, postgres, git, slack, brave-search.

## 🗺️ Temas

- Cliente (LLM app) vs Server (provee tools/resources/prompts).
- Transport: stdio (local) y Streamable HTTP (network; reemplazó a HTTP+SSE).
- Resources: read-only data (archivos, DB rows).
- Tools: funciones invocables (search, write).
- Prompts: templates reusables.
- Discovery: el client descubre dinámicamente qué hay disponible.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Host | La aplicación que usa el LLM (un chat o un editor). |
| Client | Componente del host que mantiene la conexión con un server. |
| Server | Programa que ofrece capacidades. |
| Tool | Función que el modelo puede pedir que se ejecute. |
| Resource | Dato de lectura identificado por una URI. |
| Prompt | Plantilla reutilizable que normalmente elige el usuario. |
| JSON-RPC | Formato de mensajes de pedido y respuesta en JSON. |

**Recorrido de la lección:** el problema → la intuición → quién habla con quién → los mensajes → un server mínimo → con el SDK → seguridad y diagnóstico → práctica.

### 1. El problema

Sin un estándar, cada aplicación necesita su propio conector para cada herramienta. Con 4 aplicaciones y 6 herramientas son `4 × 6 = 24` integraciones. Con un protocolo común, cada parte se implementa una vez: `4 + 6 = 10` piezas.

![Veinticuatro conexiones punto a punto frente a diez piezas con un protocolo común](img/n-por-m.svg)

### 2. La intuición

Es la idea de un puerto estándar: el fabricante del periférico no necesita conocer cada computadora. MCP no hace más inteligente al modelo; define **cómo** se descubren y se invocan las capacidades.

### 3. Quién habla con quién

El modelo **no** se conecta al server. El flujo típico es:

1. El client se conecta y ambos negocian versión y capacidades (`initialize`).
2. El client pide la lista de herramientas (`tools/list`).
3. El host le muestra al modelo nombres, descripciones y esquemas.
4. El modelo **propone** una llamada con argumentos.
5. El host decide (puede pedir aprobación) y el client envía `tools/call`.
6. El resultado vuelve al modelo como contexto.

![Secuencia de mensajes entre modelo, host con client y server](img/secuencia.svg)

Hay dos transportes estándar: **stdio**, donde el host lanza el server como proceso local, y **Streamable HTTP**, para servers por red. Este último reemplazó al transporte HTTP+SSE de la primera versión de la especificación.

### 4. Los mensajes

Un pedido lleva `id`, `method` y, si hace falta, `params`; la respuesta repite el `id` y trae `result` o `error`. Las notificaciones no llevan `id` y no esperan respuesta.

```text
-> {"jsonrpc": "2.0", "id": 7, "method": "tools/call",
    "params": {"name": "buscar", "arguments": {"consulta": "reembolso"}}}
<- {"jsonrpc": "2.0", "id": 7,
    "result": {"content": [{"type": "text", "text": "politica.md"}], "isError": false}}
```

Hay dos niveles de falla: un pedido mal dirigido (un método o una herramienta que no existen) es un **error de protocolo**; una herramienta que corre y falla devuelve un resultado con `isError: true`, para que el modelo pueda leerlo y corregirse.

### 5. Un server mínimo para ver el mecanismo

Es una versión **didáctica**: omite el transporte, la negociación y buena parte de la especificación. Sirve para entender qué hace el SDK por vos.

```python
import json

DOCS = {"docs://politica.md": "El reembolso tarda 5 días hábiles.",
        "docs://envios.md": "El envío demora 3 días."}

def buscar(consulta):
    return [uri for uri, texto in DOCS.items() if consulta.lower() in texto.lower()]

HERRAMIENTAS = {"buscar": {
    "funcion": buscar,
    "description": "Devuelve las URI de los documentos que contienen el texto.",
    "inputSchema": {"type": "object", "properties": {"consulta": {"type": "string"}},
                    "required": ["consulta"]}}}

def atender(pedido):
    metodo, params = pedido.get("method"), pedido.get("params", {})
    base = {"jsonrpc": "2.0", "id": pedido.get("id")}
    if metodo == "tools/list":
        lista = [{"name": n, "description": h.get("description"),
                  "inputSchema": h.get("inputSchema")} for n, h in HERRAMIENTAS.items()]
        return {**base, "result": {"tools": lista}}
    if metodo == "resources/read":
        uri = params.get("uri")
        if uri not in DOCS:                       # solo lo publicado: no se abren rutas libres
            return {**base, "error": {"code": -32002, "message": "recurso no encontrado"}}
        return {**base, "result": {"contents": [{"uri": uri, "text": DOCS.get(uri)}]}}
    if metodo == "tools/call":
        herramienta = HERRAMIENTAS.get(params.get("name"))
        if herramienta is None:
            return {**base, "error": {"code": -32602, "message": "herramienta desconocida"}}
        consulta = params.get("arguments", {}).get("consulta")
        if not isinstance(consulta, str) or not consulta.strip():     # validar SIEMPRE
            texto, falla = "'consulta' debe ser un texto no vacío", True
        else:
            funcion = herramienta.get("funcion")
            texto, falla = json.dumps(funcion(consulta)), False
        return {**base, "result": {"content": [{"type": "text", "text": texto}], "isError": falla}}
    return {**base, "error": {"code": -32601, "message": "método no soportado"}}
```

Ahora hacemos de client:

```python
def pedir(i, metodo, **params):
    respuesta = atender({"jsonrpc": "2.0", "id": i, "method": metodo, "params": params})
    cuerpo = respuesta.get("result", respuesta.get("error"))
    print(metodo, "->", json.dumps(cuerpo, ensure_ascii=False))

pedir(1, "tools/list")
pedir(2, "tools/call", name="buscar", arguments={"consulta": "reembolso"})
pedir(3, "tools/call", name="buscar", arguments={})
pedir(4, "tools/call", name="borrar_todo", arguments={})
pedir(5, "resources/read", uri="docs://politica.md")
pedir(6, "resources/read", uri="file:///etc/passwd")
```

El pedido 3 vuelve con `isError` verdadero; los pedidos 4 y 6 vuelven como errores.

### 6. Con el SDK oficial

Requiere instalar `mcp`; no se ejecutó.

```text
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("docs")

@mcp.tool()
def buscar(consulta: str) -> list[str]:
    """Devuelve los documentos que contienen el texto."""
    ...

@mcp.resource("docs://{nombre}")
def leer(nombre: str) -> str:
    ...

if __name__ == "__main__":
    mcp.run()          # stdio por defecto
```

El SDK deriva el esquema de los tipos y la descripción del docstring. Escribilos para quien los va a leer: el modelo. Con stdio, **no imprimas** en la salida estándar: por ahí viajan los mensajes; los logs van a stderr.

### 7. Seguridad, diagnóstico y puente

- Un server local corre con tus permisos: instalá solo código en el que confíes y limitá carpetas y credenciales.
- Descripciones y resultados pueden contener instrucciones maliciosas; tratalos como datos.
- Pedí confirmación antes de escribir, borrar o enviar algo.
- En servers por red, autenticá y validá el origen.

| Señal | Qué revisar |
|---|---|
| El server no aparece | Ruta absoluta, archivo de configuración y logs del host. |
| Se corta la conexión stdio | Algo escribió en stdout. |
| El modelo no usa la tool | Nombre y descripción poco claros. |
| Argumentos inválidos | Esquema ambiguo o falta de validación. |

MCP conviene cuando varias aplicaciones van a reutilizar la misma capacidad. Para una función de un solo programa, una llamada directa es más simple. En la **clase 154** vas a usar herramientas dentro de un loop de agente.

### Practicá antes de los ejercicios

1. ¿Tool o resource para leer un manual fijo? ¿Y para crear un ticket?
2. ¿Quién ejecuta la llamada que propone el modelo?
3. ¿Cuántas piezas hacen falta con 5 aplicaciones y 8 herramientas usando un protocolo común?
4. ¿Validar el esquema alcanza como seguridad?

**Respuestas**

1. Resource para el manual; tool para crear el ticket.
2. El client la envía y el server la ejecuta, bajo las reglas del host.
3. `5 + 8 = 13`.
4. No: faltan permisos, límites y confirmación.

### Ideas para llevarte

- MCP estandariza descubrimiento e invocación.
- El modelo propone; el software decide y ejecuta.
- Tools actúan, resources informan, prompts guían.
- Cada server amplía lo que puede salir mal: dale lo mínimo.

## 📖 Definiciones y características

- **MCP server**: programa que expone resources/tools/prompts via JSON-RPC.
- **MCP client**: typically un LLM app (Claude Desktop, Cursor, IDE plugins).
- **Resource URI**: e.g., `file:///path/to/x`, `postgres://db/table`.
- **Tool schema**: JSON Schema describing inputs/outputs.
- **fastmcp**: librería Python para escribir servers MCP rápido.

## 📂 Dataset / recursos

- [MCP servers oficiales](https://github.com/modelcontextprotocol/servers).
- Librerías: `mcp` (Python SDK), `fastmcp`.

## 🧪 Ejercicios

1. **Conectar server existente**: configurar `@modelcontextprotocol/server-filesystem` en Claude Desktop. Hacer queries sobre archivos del file system.
2. **Server propio**: con `fastmcp`, exponer un tool `search_docs(query)` sobre un corpus local.
3. **Resource**: exponer archivos `.md` como resources lectura.
4. **Prompt template**: definir `summarize(file_uri)` como prompt reusable.
5. **Multi-server**: conectar 2-3 servers simultáneos a Claude Desktop; usar conjuntamente.

## 📝 Homework verificable

MCP server propio para RAG sobre documentación:

1. `fastmcp` con tool `search(query)` que usa el RAG de clase 152.
2. Resource `list_documents()` que lista archivos indexados.
3. Conectar a Claude Desktop; usarlo en una conversación.
4. Comparar UX vs hacer RAG manual en código.

**Criterio de aceptación**: el LLM cliente puede llamar al search tool naturalmente y trae resultados relevantes.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Server no aparece en client | Config mal (`claude_desktop_config.json` en Claude Desktop). **Fix**: ver docs del client. |
| Tool schema rejected | JSON Schema inválido. **Fix**: validar con un validator. |
| stdio server no inicia | Path al executable mal. **Fix**: paths absolutos. |
| Server lento | Llamadas síncronas. **Fix**: usar `async def` tools. |
| Cliente no encuentra resource | URI mal formado. **Fix**: schema correcto. |

## ❓ Preguntas frecuentes

**❓ ¿MCP vs LangChain tools?**

LangChain tools son Python objects acoplados al framework. MCP es un protocol — funciona con cualquier LLM client que lo soporte. Más portable.

**❓ ¿OpenAI plugins / GPTs?**

Más cerrados, especificos a OpenAI. MCP open + multi-vendor.

**❓ Servers existentes utiles?**

En el repo oficial: filesystem, git, fetch (HTTP), memory. Otros (postgres, sqlite, slack, brave-search, gdrive) pasaron a archivo o los mantienen terceros.

**❓ Seguridad?**

Cada server corre con permisos del usuario. Cuidado con qué exponés. Auditar antes de instalar de terceros.

**❓ ¿OpenAI agrega MCP?**

Sí: OpenAI anunció soporte en 2025, y otros vendors también (Microsoft Copilot Studio, etc.).

## 🔗 Referencias

- [MCP spec](https://modelcontextprotocol.io/).
- [MCP servers official repo](https://github.com/modelcontextprotocol/servers).
- [fastmcp](https://github.com/jlowin/fastmcp).
- Anthropic blog (Nov 2024), *Introducing the Model Context Protocol*.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-153-mcp-model-context-protocol-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-153-mcp-model-context-protocol-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 154 — Agentes: tool use, ReAct, multi-agent](../154-agentes-tool-use-react-multi-agent/README.md)
