# Clase 213 — Streaming intro: Kafka, Kinesis

> Parte: **5 — Ingeniería de Datos** · Fuente: Kreps, [*Building a Real-Time Data Pipeline*](https://www.confluent.io/blog/build-real-time-data-pipeline/) + Narkhede, Shapira, Palino *Kafka: The Definitive Guide* (O'Reilly, 2ª ed., 2021) + Reis & Housley **cap. 7**. ⏱️ Duración estimada: **85 min**.
>
> 🎚️ **Nivel:** Intermedio-Avanzado

## 🎯 Objetivo

Entender el modelo **streaming** vs batch (Clase 208), producir y consumir mensajes en **Kafka** (con `confluent-kafka` o `kafka-python`), comparar contra **AWS Kinesis Data Streams** (managed equivalent), y reconocer los 3 problemas clásicos de streaming: **exactly-once**, **out-of-order events**, **backpressure**.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Diferenciar batch (datos llegan en bloques) de streaming (datos llegan continuos, baja latencia).
- Producir mensajes a un **topic** Kafka con keys (garantiza orden por key, distribuye load).
- Consumir con **consumer groups**: partitions distribuidas entre consumers, offset management.
- Diseñar para **at-least-once** (default razonable) y entender qué requiere **exactly-once** (transactional API).
- Decidir Kafka (self-hosted o Confluent Cloud) vs Kinesis (AWS) vs Pub/Sub (GCP) vs Event Hubs (Azure).

## 🗺️ Temas

| # | Tema | Por qué importa |
|---|---|---|
| 1 | Batch vs streaming — el espectro real | Spectrum: batch → micro-batch → streaming → real-time. |
| 2 | Kafka model: topic, partition, offset | Vocabulario obligatorio. |
| 3 | Producer: keys, acks, idempotence | Garantías que querés desde el día 1. |
| 4 | Consumer groups + rebalancing | Cómo escalan los consumers. |
| 5 | Delivery semantics: at-most/at-least/exactly-once | Trade-offs reales con código. |
| 6 | Kinesis comparison | Mismo modelo, vendor-specific. |

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Evento | Un hecho con hora: «el usuario 7 hizo clic». |
| Topic y partición | Un log con nombre, dividido en varios logs ordenados. |
| Offset | La posición de un mensaje dentro de una partición. |
| Commit | Anotar hasta dónde leyó un grupo de consumidores. |
| Lag | Mensajes escritos que todavía no se confirmaron como leídos. |

**Recorrido de la lección:** el problema → el log y las claves → commits y duplicados → lag → eventos tardíos → Kafka y Kinesis.

> Kafka necesita un broker y no está instalado aquí: los bloques `python` simulan el mecanismo con la biblioteca estándar. No miden rendimiento ni reproducen el hash exacto de Kafka.

### 1. El problema

Un proceso nocturno detecta un fraude al día siguiente. Para reaccionar en segundos, los datos tienen que procesarse a medida que llegan, y el que produce no debería quedarse esperando al que consume.

### 2. La intuición

Un cuaderno de bitácora donde solo se agrega al final. Cada lector usa su propio señalador. Leer no borra nada: se puede volver atrás mientras la página no haya vencido según la política de retención.

### 3. El mecanismo paso a paso

El productor elige la partición a partir de un hash de la clave: `hash(clave) % particiones`. La misma clave cae en la misma partición (si no cambia la cantidad de particiones), así que sus eventos conservan el orden. **Entre** particiones no hay orden global.

```python
import zlib

PARTICIONES = 3
log = [[] for _ in range(PARTICIONES)]

def producir(clave, valor):
    p = zlib.crc32(clave.encode()) % PARTICIONES
    destino = log.__getitem__(p)
    destino.append((clave, valor))
    return p, len(destino) - 1                # partición y offset

for clave, valor in [("ana", "login"), ("beto", "login"), ("ana", "compra"),
                     ("caro", "login"), ("ana", "logout")]:
    print(clave, valor, producir(clave, valor))
```

Los tres eventos de `ana` caen en la misma partición con offsets crecientes.

![Topic con tres particiones repartidas entre dos consumidores de un grupo](img/particiones.svg)

Dentro de un **grupo**, cada partición la lee un solo consumidor. Con 3 particiones y 2 consumidores, uno atiende dos. Con 4 consumidores, uno queda ocioso.

### 4. Cuándo confirmar: perder o repetir

El consumidor procesa y confirma. Si se cae entre una cosa y la otra, el orden decide qué pasa. Simulamos una caída en el mensaje de offset 2:

```python
mensajes = [(0, 10), (1, 20), (2, 30), (3, 40)]        # (id, monto)

def consumir(confirmar_antes, idempotente=False):
    confirmado, cobros, vistos, cayo = 0, [], set(), False
    while confirmado < len(mensajes):
        for offset in range(confirmado, len(mensajes)):
            ident, monto = mensajes[offset]
            if confirmar_antes:
                confirmado = offset + 1
                if offset == 2 and not cayo:           # cae antes de procesar
                    cayo = True
                    break
            if not idempotente or ident not in vistos:
                cobros.append(monto)
                vistos.add(ident)
            if not confirmar_antes:
                if offset == 2 and not cayo:           # cae antes de confirmar
                    cayo = True
                    break
                confirmado = offset + 1
    return sum(cobros)

print("at-most-once:", consumir(True))
print("at-least-once:", consumir(False))
print("at-least-once idempotente:", consumir(False, idempotente=True))
```

El total correcto es 100. Confirmar antes da **70** (se perdió un cobro). Confirmar después da **130** (se repitió). Confirmar después y descartar identificadores ya vistos da **100**.

![Totales cobrados con tres estrategias frente al total correcto de 100](img/entregas.svg)

El `set` de la simulación vive en memoria. En un sistema real, el identificador y el efecto tienen que guardarse **juntos**, por ejemplo con una clave primaria en la misma base. Usá un identificador único del evento: dos eventos distintos pueden compartir usuario y hora.

El *producer idempotente* de Kafka evita duplicados causados por reintentos del envío; no evita que tu consumidor reprocese. Las transacciones, disponibles en el propio productor, permiten *exactly-once* dentro de Kafka (leer, escribir y confirmar offsets); un efecto externo, como mandar un correo, necesita su propia protección.

### Lag y eventos tardíos

```python
lag, historia = 0, []
for segundo in range(1, 11):
    capacidad = 80 if segundo <= 5 else 150      # a los 5 s sumamos capacidad
    lag = max(0, lag + 100 - capacidad)          # llegan 100 por segundo
    historia.append(lag)
print(historia)
```

El lag sube 20 por segundo hasta 100 y, al ampliar la capacidad, baja a 0. Lo que importa es la tendencia.

Además, los eventos pueden llegar desordenados. La **hora del evento** no es la hora de llegada:

```python
from collections import Counter

llegadas = [5, 20, 55, 65, 40, 70, 130, 58]     # segundo en que ocurrió, en orden de llegada
ventanas = Counter(60 * (t // 60) for t in llegadas)
print(sorted(ventanas.items()))
```

Los eventos de los segundos 40 y 58 llegan tarde, pero se cuentan en la ventana que empieza en 0, que suma 5. Un motor de streaming necesita decidir cuánto esperar antes de cerrar una ventana (*watermark*) y qué hacer con lo que llega después.

### 5. Kafka y Kinesis reales

```text
from confluent_kafka import Consumer
c = Consumer({"bootstrap.servers": "localhost:9092", "group.id": "cobros",
              "enable.auto.commit": False, "auto.offset.reset": "earliest"})
c.subscribe(["clicks"])
while True:
    msg = c.poll(1.0)
    if msg is None or msg.error():
        continue                      # en producción, registrar el error
    procesar(msg.value())             # idempotente
    c.commit(message=msg, asynchronous=False)
```

En Kinesis, el *shard* cumple el papel de la partición y el *sequence number* el del offset; el *shard iterator* es el cursor para leer. La biblioteca KCL coordina consumidores.

Sobre el productor: activar la idempotencia no obliga a usar claves ni destruye el paralelismo. En el cliente Java viene activada por defecto desde Kafka 3.0; en `confluent-kafka` hay que pedirla con `enable.idempotence`.

### Diagnóstico y cuándo usarlo

1. **Lag creciente:** optimizá el procesamiento o sumá consumidores, hasta el número de particiones.
2. **Una sola partición atrasada:** clave desbalanceada.
3. **Duplicados:** son esperables en *at-least-once*; hacé idempotente el efecto.

Usá streaming si la demora cambia el valor del dato. Si un resumen diario alcanza, batch es más simple y barato.

La **clase 214** trata cómo se guardan los datos para consultarlos después.

### Practicá antes de los ejercicios

1. ¿Dónde se garantiza el orden?
2. Con 6 particiones y 8 consumidores en un grupo, ¿cuántos quedan ociosos?
3. ¿Qué riesgo tiene confirmar antes de procesar?
4. ¿Qué indica un lag que crece sin parar?

**Respuestas**

1. Dentro de cada partición.
2. Dos.
3. Perder mensajes.
4. Que se produce más rápido de lo que se consume.

### Ideas para llevarte

- Un topic es un log, no una cola que borra al leer.
- La clave decide partición y orden.
- *At-least-once* con efectos idempotentes cubre muchos casos.
- Distinguí hora del evento y hora de llegada.

## 📖 Definiciones y características

- **Topic**: log durable, particionado, append-only. Análogo a una "tabla" en streaming.
- **Partition**: subset ordenado del topic. Cada partition tiene un único consumer dentro de un consumer group. Más partitions → más paralelismo.
- **Offset**: posición del consumer dentro de una partition. Persistido en Kafka (`__consumer_offsets` topic) o externamente.
- **Producer**: escribe mensajes a un topic. Puede especificar `key` (decide partition vía hash → mensajes con misma key van a la misma partition → orden garantizado por key).
- **Consumer**: lee mensajes de un topic en un consumer group. Si un consumer muere, otro toma sus partitions (rebalancing).
- **Consumer group**: lógicamente "un consumidor". 3 consumers en el mismo grupo se dividen las partitions; 3 grupos distintos cada uno ve todos los mensajes.
- **At-most-once**: mensaje se pierde si falla algo. `acks=0`.
- **At-least-once**: mensaje puede llegar duplicado. `acks=all` + `enable_auto_commit=False` + commit después de procesar. **Default razonable**.
- **Exactly-once**: requiere idempotent producer (`enable.idempotence=true`) + transactional API (directa o vía Kafka Streams o Flink). Caro, complejo, no siempre necesario.
- **Backpressure**: cuando consumer no procesa tan rápido como producer escribe → lag crece. Acción: escalar consumers, o aplicar throttling al producer.
- **Kinesis Data Stream**: AWS-managed. "Shard" ≈ partition, "sequence number" ≈ offset, KCL (Kinesis Client Library) ≈ consumer group. Mismo modelo conceptual, distintos nombres.

## 📂 Dataset / recursos

- **Kafka local**: `docker-compose` con Kafka (KRaft mode, sin Zookeeper) + Kafka UI.
- **Stream sintético**: producer genera "click events" cada 100 ms.
- Librerías: `confluent-kafka>=2.5` (más robusta) o `kafka-python>=2.0` (más simple), `faker` para data sintética.

## 🧪 Ejercicios

1. **Setup local**: docker-compose con Kafka + Kafka UI. Crear topic `clicks` con 4 partitions. Verificar con `docker exec kafka kafka-topics --list ...`.
2. **Producer**: script Python que produce 1000 mensajes con `key=user_id`, `value={"page":"/foo","ts":...}`. Verificar en Kafka UI que mensajes con mismo `user_id` caen en la misma partition.
3. **Consumer 1 instancia**: `consumer.subscribe(['clicks'])` + loop `for msg in consumer`. Procesar = `print(msg.value())`. Commitear offset cada 100 mensajes.
4. **Consumer group, 2 instancias**: levantar 2 consumers con mismo `group.id`. Confirmar que se reparten las 4 partitions (2-2). Matar uno, observar rebalancing — el otro toma las 4.
5. **At-least-once explícito**: `enable.auto.commit=False`, procesar mensaje, `consumer.commit()`. Si crash entre procesar y commit → duplicate al reiniciar.

## 📝 Homework verificable

Sistema con:

1. Producer Python que simula 100 eventos/s durante 1 min (sintéticos con `faker`).
2. 3 consumers en el mismo group consumiendo de un topic con 6 partitions.
3. Cada consumer procesa y escribe a una tabla DuckDB (idempotente: PK = `(user_id, event_ts)`).
4. Métrica de **consumer lag** monitoreada (chequear `kafka-consumer-groups --describe`).
5. Demonstración: matar 1 consumer durante la corrida y verificar rebalancing + cero pérdida de mensajes.
6. README comparando con un equivalente en Kinesis (snippet de código sin necesidad de cuenta AWS).

**Criterio de aceptación**: 6000 mensajes producidos → 6000 mensajes en DuckDB (sin duplicados gracias a PK), consumer lag estabiliza <1000, rebalancing funcionó.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `Topic does not exist` aunque acabás de crearlo | Auto-create topics está deshabilitado y crearlo desde el cliente requiere AdminClient. **Fix**: crearlo via CLI o `AdminClient.create_topics()`. |
| Consumer lag crece infinito | Consumer no procesa rápido suficiente. **Fix**: (a) más consumers (hasta = N partitions), (b) más partitions en el topic, (c) optimizar el processing. |
| Mensajes duplicados al reiniciar consumer | Falta commit del último offset procesado. **Fix**: `enable.auto.commit=False` + commit manual post-process. |
| `UnknownTopicOrPartitionError` intermitente | Rebalancing en curso. **Fix**: catch y reintentar; o usar `RebalanceListener` para hacer cleanup. |
| Performance horrible con `enable.idempotence=True` | La idempotencia suele costar poco y no exige keys. **Fix**: medir y revisar `acks`, `linger.ms`, tamaño de lote y red antes de desactivarla. |
| `Producer.flush()` se cuelga | Network unreachable. **Fix**: agregar timeout, configurar `delivery.timeout.ms`. |
| Kafka UI no muestra topics | UI conectada a broker antes que esté ready. **Fix**: agregar healthcheck en docker-compose, depends_on con condition. |

## ❓ Preguntas frecuentes

**❓ ¿Cuándo necesito streaming en vez de batch?**

Cuando: (1) latencia importa (fraud detection: minutos), (2) volume es alto y constante (logs, telemetría), (3) data es continuamente generada (clickstream, IoT). Si tus datos llegan en cron diario y no urge: batch. La regla: **batch primero, streaming cuando duela**.

**❓ Kafka self-hosted o Confluent Cloud?**

Self-hosted: control total, costo en EC2/operaciones. Confluent Cloud (managed): no operás brokers, pagás más. Para empezar: Confluent Cloud free tier. Para escala >100 MB/s sostenido: el TCO favorece self-hosted o Confluent Cloud Enterprise.

**❓ Kafka vs Kinesis vs Pub/Sub?**

- **Kafka**: open-source, multi-cloud, ecosistema enorme (Kafka Connect, Kafka Streams, ksqlDB).
- **Kinesis**: AWS-native, integrado con Lambda/Firehose. Más limitado (shards manualmente escalados; Kinesis On-Demand mejora esto).
- **Pub/Sub**: GCP-native, simpler API (pull/push, no shards expuestos), gestionado al 100%.

Para multi-cloud o vendor-neutral: Kafka. Para AWS/GCP-native simple: Kinesis/Pub/Sub.

**❓ ¿Cuándo necesito exactly-once?**

Casi nunca. **At-least-once + idempotent consumer** (idempotency via PK en DB) resuelve el 95% de los casos. Exactly-once con transactional API tiene 20-30% overhead. Reservarlo para: pagos, billing.

**❓ ¿Cómo manejo schemas evolucionando?**

**Schema Registry** (Confluent, AWS Glue, Apicurio): producer registra schema Avro/Protobuf, consumer lo lee. Compatibilidad checks evita producer rompiendo consumers downstream.

**❓ ¿Streaming SQL? ¿Flink, Spark Streaming, ksqlDB?**

Para queries continuas (windowed aggregates, joins de streams):
- **Kafka Streams**: lib Java/Scala, embed en tu app.
- **ksqlDB**: SQL sobre Kafka topics.
- **Apache Flink**: streaming-first, stateful, exactly-once.
- **Spark Structured Streaming**: micro-batch (latencia ~seconds), reusa skills de Spark.

Para Python: PyFlink y Spark Structured Streaming son los más usados.

## 🔗 Referencias

- Narkhede, Shapira, Palino *Kafka: The Definitive Guide* (O'Reilly, 2ª ed., 2021).
- [Kafka docs](https://kafka.apache.org/documentation/) — *Quickstart*, *Producer/Consumer configs*.
- [Confluent Cloud free tier](https://www.confluent.io/confluent-cloud/tryfree/).
- Reis & Housley *Fundamentals of Data Engineering* (O'Reilly, 2022) **cap. 7**.
- [Awesome Kafka](https://github.com/monksy/awesome-kafka).

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-213-streaming-intro-kafka-kinesis-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-213-streaming-intro-kafka-kinesis-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 214 — Formatos columnares: Parquet, Avro](../214-formatos-columnares-parquet-avro/README.md)
