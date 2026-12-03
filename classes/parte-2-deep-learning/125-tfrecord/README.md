# Clase 125 — TFRecord

> Parte: **2 — Deep Learning** · Fuente: Géron, **cap. 13** § *The TFRecord Format*. ⏱️ Duración estimada: **60 min**.
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Aprender el formato **TFRecord** — el formato binario nativo de TF, optimizado para datasets grandes (cientos de GB) que no caben en RAM. Saber escribirlo (`tf.io.TFRecordWriter`), parsearlo (`tf.io.parse_single_example`), y por qué es estándar en TPU/Vertex AI para training a escala.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Serializar un `tf.train.Example` con `Features` ↔ `Feature` (BytesList, Int64List, FloatList).
- Escribir TFRecord shards: `with tf.io.TFRecordWriter('file.tfrecord') as w: w.write(serialized)`.
- Leer con `tf.data.TFRecordDataset('file.tfrecord').map(parse_fn)`.
- Splitear datasets grandes en múltiples shards (`*.tfrecord-00000-of-00010`) para paralelizar reads.
- Reconocer cuándo TFRecord vale la pena vs alternativas modernas (Parquet, WebDataset).

## 🗺️ Temas

- `tf.train.Example`: estructura protobuf con `Features` (dict de strings a Feature).
- `Feature` types: `BytesList`, `Int64List`, `FloatList`.
- Serialize → escribir → leer → parse.
- Sharding: `data.tfrecord-NNNNN-of-MMMMM`.
- `Dataset.bucket_by_sequence_length` para batches eficientes por longitud (NLP).

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| Serializar | Convertir una estructura en una secuencia de bytes. |
| Registro | Un bloque de bytes dentro del archivo, normalmente un ejemplo. |
| Protobuf | Formato binario de Google que usa `tf.train.Example`. |
| Checksum (CRC) | Número de control para detectar datos dañados. |
| Schema | Descripción de qué campos hay y de qué tipo. |
| Shard | Uno de los varios archivos en que se divide un dataset. |

**Recorrido de la lección:** el problema → qué hay dentro del archivo → un escritor y lector propios → `Example` y schema → shards y compresión → diagnóstico.

### 1. El problema que resuelve

Abrir cientos de miles de archivos chicos es lento, y un arreglo gigante puede no entrar en memoria. TFRecord junta muchos ejemplos en pocos archivos que se leen en orden, de principio a fin.

**Analogía:** en vez de buscar cada hoja suelta en un cajón distinto, las encuadernás en tomos y los leés página por página.

### 2. Qué hay dentro del archivo

Cada registro se guarda así:

| Campo | Bytes |
|---|---|
| Longitud de los datos | 8 |
| CRC de la longitud | 4 |
| Datos | los que indique la longitud |
| CRC de los datos | 4 |

![Estructura de un registro TFRecord: longitud, CRC, datos y CRC](img/registro.svg)

Un registro de 5 bytes ocupa `5 + 16 = 21`. El formato no incluye un índice: para llegar al registro 500 hay que pasar por los anteriores. Por eso no sirve para acceso aleatorio.

### 3. Un escritor y un lector propios

Para ver el mecanismo, lo reproducimos en memoria. El control es un CRC32C con una transformación (“máscara”) definida por el formato.

```python
import struct

def crc32c(datos):
    crc = 0xFFFFFFFF
    for byte in datos:
        crc ^= byte
        for _ in range(8):
            crc = (crc >> 1) ^ (0x82F63B78 if crc & 1 else 0)
    return crc ^ 0xFFFFFFFF

def mascara(datos):
    c = crc32c(datos)
    return (((c >> 15) | (c << 17)) + 0xA282EAD8) & 0xFFFFFFFF

def escribir(registros):
    salida = b""
    for datos in registros:
        largo = struct.pack("<Q", len(datos))
        salida += largo + struct.pack("<I", mascara(largo))
        salida += datos + struct.pack("<I", mascara(datos))
    return salida

def leer(blob):
    pos = 0
    while pos < len(blob):
        largo = blob[pos:pos + 8]
        assert struct.unpack("<I", blob[pos + 8:pos + 12])[0] == mascara(largo), "largo dañado"
        n = struct.unpack("<Q", largo)[0]
        datos = blob[pos + 12:pos + 12 + n]
        assert struct.unpack("<I", blob[pos + 12 + n:pos + 16 + n])[0] == mascara(datos), "dato dañado"
        yield datos
        pos += 16 + n

blob = escribir([b"hola!", b"chau"])
print(len(blob), list(leer(blob)))

roto = bytearray(blob)
roto[13] ^= 1                                    # cambiar un bit de los datos
try:
    list(leer(bytes(roto)))
except AssertionError as error:
    print("detectado:", error)
```

Los dos registros ocupan `21 + 20 = 41` bytes, y el bit cambiado se detecta. En tus proyectos usá las funciones de TensorFlow; este código es para entender.

### 4. `Example` y schema

El archivo solo guarda bytes. Para que signifiquen “imagen” y “etiqueta” se usa `tf.train.Example` (esquema, no se ejecuta aquí):

```text
ejemplo = tf.train.Example(features=tf.train.Features(feature={
    "image": tf.train.Feature(bytes_list=tf.train.BytesList(value=[img.tobytes()])),
    "label": tf.train.Feature(int64_list=tf.train.Int64List(value=[int(y)])),
}))
writer.write(ejemplo.SerializeToString())

schema = {"image": tf.io.FixedLenFeature([], tf.string),
          "label": tf.io.FixedLenFeature([], tf.int64)}

def parse(registro):
    f = tf.io.parse_single_example(registro, schema)
    img = tf.reshape(tf.io.decode_raw(f["image"], tf.uint8), (28, 28))
    return img, f["label"]
```

Los bytes crudos no recuerdan forma ni tipo: tenés que aplicarlos igual que al escribir.

### 5. Shards y compresión

Con varios archivos se puede leer en paralelo y mezclar el orden de los archivos en cada epoch.

![Dataset repartido en shards y leído de forma intercalada](img/shards.svg)

La compresión depende de cuánta repetición haya en los datos:

```python
import gzip
import numpy as np

rng = np.random.default_rng(0)
ceros = np.zeros(784, dtype=np.uint8).tobytes()
ruido = rng.integers(0, 256, 784, dtype=np.uint8).tobytes()
for nombre, datos in [("ceros", ceros), ("ruido", ruido)]:
    blob = escribir([datos])
    print(nombre, len(blob), len(gzip.compress(blob)))
print(60_000 * (784 + 16))      # 60.000 imágenes crudas, sin contar protobuf
```

Una imagen toda en cero se reduce muchísimo; el ruido no se reduce. Los datos ya comprimidos (JPEG, PNG) suelen ganar poco. El último número, 48.000.000 bytes, es un piso para 60.000 imágenes de 28×28 sin comprimir.

### 6. Diagnóstico y cuándo usarlo

- **Falla el parseo:** compará nombres, tipos y tamaños del schema con lo que escribiste. Inspeccioná un registro.
- **Error al leer un archivo comprimido:** indicá el mismo `compression_type` al leer.
- **Las clases llegan agrupadas:** mezclá antes de escribir los shards.
- **No hay mejora:** si los datos entran en memoria, puede que no haya nada que ganar.

Usalo con TensorFlow y muchos datos leídos en secuencia. Para tablas que querés consultar por columnas, Parquet es más cómodo. En la **clase 126** el preprocesamiento pasa a formar parte del modelo.

### Practicá antes de los ejercicios

1. ¿Cuánto ocupa un registro de 100 bytes?
2. ¿Por qué hay un CRC separado para la longitud?
3. Si 60.000 ejemplos se reparten parejo en 10 shards, ¿cuántos hay en cada uno?
4. ¿Qué pasa si escribís `float32` y decodificás como `uint8`?

**Respuestas**

1. 116 bytes.
2. Para no confiar en un tamaño dañado al leer los datos.
3. 6.000.
4. Obtenés cuatro veces más elementos y sin el significado original.

### Ideas para llevarte

- TFRecord es una secuencia de registros con longitud y controles.
- No trae índice: está hecho para leer en orden.
- El schema vive en tu código y debe coincidir con lo escrito.
- Los shards permiten paralelismo y mezcla de archivos.
- La compresión se decide midiendo.

## 📖 Definiciones y características

- **TFRecord**: archivo binario de records seriales protobuf. Eficiente, splitteable, compresible.
- **`tf.train.Example`**: proto que envuelve un dict de features.
- **`SerializeToString()`**: convierte el Example en bytes para escribir.
- **`parse_single_example(serialized, feature_spec)`**: parsea con un schema declarado.
- **Sharding**: dividir un dataset en N archivos → reads paralelos vía `interleave`.

## 📂 Dataset / recursos

- Fashion-MNIST exportado a TFRecord.
- Librerías: `tensorflow`.

## 🧪 Ejercicios

1. **Escribir**: convertir Fashion-MNIST (60 000 imágenes) a 10 shards TFRecord. Cada Example tiene `image` (bytes) y `label` (int).
2. **Leer y parsear**: `ds = tf.data.TFRecordDataset(glob.glob('shards/*.tfrecord')).map(parse_fn)`. Iterar y verificar shapes.
3. **Compresión**: escribir con `options=tf.io.TFRecordOptions(compression_type='GZIP')`. Comparar tamaño.
4. **Reads paralelos**: `ds = ds.interleave(lambda f: tf.data.TFRecordDataset(f), num_parallel_calls=AUTOTUNE)`. Medir speedup vs lectura serial.
5. **Schema**: usar `tf.io.FixedLenFeature` (tamaño fijo) vs `VarLenFeature` (variable, returns SparseTensor).

## 📝 Homework verificable

Pipeline completo de Fashion-MNIST con TFRecord:

1. Escribir 10 shards.
2. Leer con interleave + map + batch + prefetch.
3. Entrenar un modelo y comparar tiempo vs cargar desde NumPy.

**Criterio de aceptación**: el pipeline TFRecord debe escalar mejor cuando los datos no caben en RAM (simular limitando RAM si es necesario); para Fashion-MNIST en RAM, los tiempos deben ser similares.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| `parse_single_example` falla con "Key not found" | Schema no coincide con lo escrito. **Fix**: imprimir features escritas. |
| Tamaño TFRecord enorme | No comprimiste. **Fix**: `compression_type='GZIP'` o `'ZLIB'`. |
| `tf.io.parse_tensor` vs `parse_single_example` confusión | Para tensores serializados con `tf.io.serialize_tensor`. **Fix**: usar el match correcto. |
| Reads serializados secuenciales en un único shard | El throughput está limitado por 1 disco. **Fix**: shardear y leer en paralelo. |
| Sin `drop_remainder` los últimos batches tienen size variable | Algunos modelos rompen. **Fix**: `batch(N, drop_remainder=True)`. |

## ❓ Preguntas frecuentes

**❓ ¿TFRecord o Parquet?**

TFRecord para TF/JAX. Parquet para data science general (Polars, Spark, DuckDB). PyTorch tiene **WebDataset** que es similar a TFRecord pero más portable (tarballs).

**❓ ¿Cuándo TFRecord es necesario?**

Cuando los datos no caben en RAM (>10 GB) y querés training rápido. Para datasets chicos (< 1 GB), arrays NumPy alcanzan.

**❓ ¿Cuántos shards?**

Regla práctica: 100-1000 archivos, cada uno 100 MB - 1 GB. Para TPU training, ≥ 8 shards por nodo.

**❓ ¿Comprimir o no?**

Comprimir si I/O es el bottleneck. Si CPU es el cuello (decode lento), no comprimir. Probá ambos.

**❓ ¿Hugging Face datasets?**

Sí, formato moderno (basado en Arrow/Parquet) con caching automático y API más amigable. Para LLMs, default industrial. Saber TFRecord es útil legacy pero `datasets` lo está reemplazando.

## 🔗 Referencias

- Géron, **cap. 13** — *The TFRecord Format*.
- [TF — TFRecord and tf.train.Example](https://www.tensorflow.org/tutorials/load_data/tfrecord).
- [WebDataset](https://github.com/webdataset/webdataset) — alternativa PyTorch.
- [Hugging Face datasets](https://huggingface.co/docs/datasets/) — alternativa moderna multi-framework.

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-125-tfrecord-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-125-tfrecord-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 126 — Keras preprocessing layers](../126-keras-preprocessing-layers/README.md)
