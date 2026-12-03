# Clase 147 — Whisper: ASR, transcripción, traducción de audio

> Parte: **2 — Deep Learning** · Fuente: Radford et al. (2022) Whisper + OpenAI release notes. ⏱️ Duración estimada: **70 min**.
>
> 🎚️ **Nivel:** Avanzado

## 🎯 Objetivo

Usar **Whisper** (OpenAI 2022, open-source) — el modelo de **ASR (Automatic Speech Recognition)** multilenguaje que destronó a Google STT y AWS Transcribe en accuracy. Cubrir transcripción, traducción a inglés, timestamps, word-level timing. Alternativas modernas: **Whisper-large-v3**, **distil-whisper** (4× más rápido), **insanely-fast-whisper**.

## 📚 Resultados de aprendizaje

Al finalizar, el estudiante podrá:

- Cargar Whisper con `transformers` (`openai/whisper-large-v3`) o `openai-whisper` (lib oficial).
- Transcribir audio en cualquier idioma (99+ soportados).
- Aplicar `task='translate'` para traducir directo a inglés.
- Obtener timestamps a nivel palabra para subtítulos.
- Usar **distil-whisper** para inference 4-6× más rápida con calidad similar (orientado al inglés).

## 🗺️ Temas

- Arquitectura: encoder-decoder Transformer + spectrogram input.
- Tamaños: `tiny`, `base`, `small`, `medium`, `large-v3`.
- Languages: detectado automático o explícito.
- Tareas: `transcribe` (en idioma origen), `translate` (→ inglés).
- Diarization (quién habla): no built-in, requiere `pyannote.audio` separado.
- Long-form audio: chunking con overlap.

## 🧠 Explicación paso a paso

### Antes de empezar

| Palabra | En una frase |
|---|---|
| ASR | Reconocimiento automático del habla: de audio a texto. |
| Frecuencia de muestreo | Cuántos números por segundo describen el audio. |
| Espectrograma | Energía de cada frecuencia a lo largo del tiempo. |
| Escala mel | Escala de frecuencias inspirada en cómo oímos. |
| Chunk | Ventana de audio que se procesa de una vez. |
| WER | Errores de palabras dividido por las palabras de referencia. |
| SRT | Formato de texto para subtítulos. |

**Recorrido de la lección:** el problema → la intuición → del sonido a una imagen → el modelo → audios largos → WER → subtítulos → código real → diagnóstico → práctica.

### 1. El problema

El audio es una lista larguísima de números: a 16.000 muestras por segundo, un minuto son 960.000. Las palabras duran distinto, hay ruido, acentos y silencios. Hace falta una representación más compacta y un modelo que escriba la secuencia de texto.

### 2. La intuición

Un espectrograma es como una partitura: muestra qué «notas» suenan en cada instante. Whisper tiene dos partes: un **encoder** que lee la partitura entera y un **decoder** que escribe el texto token por token, consultándola con cross-attention (clase 142).

### 3. Del sonido al espectrograma

Se corta la señal en ventanas cortas superpuestas y se aplica la transformada de Fourier a cada una. Con ventanas de 25 ms (400 muestras) y saltos de 10 ms (160), 30 segundos producen unos 3.000 cuadros.

Fabricamos un audio sintético: un tono de 440 Hz, silencio y un tono de 1.000 Hz.

```python
import numpy as np

sr = 16000
t = np.arange(int(0.5 * sr)) / sr
audio = np.concatenate([np.sin(2 * np.pi * 440 * t),
                        np.zeros_like(t),
                        np.sin(2 * np.pi * 1000 * t)])

def espectrograma(x, ventana=400, salto=160):
    inicios = range(0, len(x) - ventana + 1, salto)
    cuadros = np.stack([x[i:i + ventana] * np.hanning(ventana) for i in inicios])
    return np.abs(np.fft.rfft(cuadros, axis=1))        # (cuadros, frecuencias)

E = espectrograma(audio)
frecuencias = np.fft.rfftfreq(400, 1 / sr)
print(len(audio) / sr, "s", E.shape)
for cuadro in (20, 70, 120):
    print(cuadro, E[cuadro].max().round(1), frecuencias[E[cuadro].argmax()])
print(30 * sr // 160)                                  # cuadros en 30 s
```

Los máximos caen en 440 y 1.000 Hz; el cuadro del medio es silencio (energía 0, así que su «frecuencia» no significa nada).

![Espectrograma de un tono de 440 Hz, un silencio y un tono de 1000 Hz](img/espectrograma.svg)

Whisper va un paso más: agrupa las frecuencias en bandas mel (80, o 128 en `large-v3`) y toma el logaritmo. El procesador del modelo se ocupa de eso.

### 4. Qué produce el decoder

El texto empieza con tokens de control que indican idioma y **tarea**: `transcribe` escribe en el idioma hablado; `translate` escribe en inglés. La tarea de traducción no apunta a otros idiomas. También hay tokens de tiempo para marcar segmentos.

Si no indicás el idioma, el modelo lo estima. Cuando ya lo sabés, pasarlo evita un error posible. La calidad varía entre idiomas: medila en el tuyo.

### 5. Audios más largos que 30 segundos

El encoder trabaja con ventanas de 30 s. Una estrategia es cortar con **solape**, para que una palabra partida en un borde aparezca entera en otra ventana.

```python
def ventanas(duracion, largo=30, solape=5):
    inicio, salida = 0, []
    while True:
        fin = min(inicio + largo, duracion)
        salida.append((inicio, fin))
        if fin == duracion:
            return salida
        inicio += largo - solape

print(ventanas(80))
```

![Tres ventanas de 30 segundos con 5 segundos de solape sobre un audio de 80 segundos](img/ventanas.svg)

Después hay que unir los textos sin repetir las zonas compartidas. Existe otra estrategia, secuencial, que avanza la ventana según los timestamps; por eso dos herramientas pueden dar textos distintos con los mismos pesos.

### 6. Medir: WER

`WER = (sustituciones + borrados + inserciones) / palabras de referencia`. Referencia: «no quiero café ahora». Salida: «quiero un café ahora». Se borró «no» y se insertó «un»: `2 / 4 = 0.50`. Fijate que perder el «no» invierte el sentido, aunque cuente como un error más.

```python
def wer(referencia, salida):
    r, s = referencia.lower().split(), salida.lower().split()
    D = np.zeros((len(r) + 1, len(s) + 1), int)
    D[:, 0], D[0, :] = np.arange(len(r) + 1), np.arange(len(s) + 1)
    for i in range(1, len(r) + 1):
        for j in range(1, len(s) + 1):
            D[i, j] = min(D[i - 1, j] + 1, D[i, j - 1] + 1,
                          D[i - 1, j - 1] + (r[i - 1] != s[j - 1]))
    return D[-1, -1] / len(r)

print(wer("no quiero café ahora", "quiero un café ahora"))
print(wer("sí", "sí claro que sí"))                # puede superar 1
```

Definí cómo tratás mayúsculas, puntuación y números antes de comparar modelos.

### 7. Subtítulos SRT

Cada bloque lleva número, intervalo `HH:MM:SS,mmm` y texto, separados por una línea vacía.

```python
def marca(segundos):
    ms = round(segundos * 1000)
    h, ms = divmod(ms, 3_600_000)
    m, ms = divmod(ms, 60_000)
    s, ms = divmod(ms, 1000)
    return f"{h:02}:{m:02}:{s:02},{ms:03}"

segmentos = [(0.0, 2.4, "Hola a todos."), (2.4, 5.15, "Empecemos la clase.")]
for n, (a, b, texto) in enumerate(segmentos, 1):
    print(f"{n}\n{marca(a)} --> {marca(b)}\n{texto}\n")
```

Los timestamps de Whisper son estimaciones; revisalos contra el audio.

### 8. Con el modelo real

No se ejecuta acá: faltan las librerías, los pesos y un archivo de audio.

```text
pipe = pipeline("automatic-speech-recognition", model="openai/whisper-base")
resultado = pipe("clase.wav", chunk_length_s=30, return_timestamps=True,
                 generate_kwargs={"language": "es", "task": "transcribe"})
```

### 9. Diagnóstico y cuándo usarlo

- **Texto inventado en silencios o música:** recortá con detección de voz (VAD) y revisá esos tramos.
- **Frases repetidas en bucle:** probá sin condicionar con el texto anterior.
- **Nombres propios mal escritos:** revisión humana o un glosario posterior.
- **Calidad muy baja:** escuchá el audio que realmente recibe el modelo: muestreo, canales y volumen.

Elegí el tamaño midiendo WER, latencia y memoria en una muestra tuya. Para español no asumas que un modelo destilado sirve: `distil-large-v3` está orientado al inglés. Whisper no identifica quién habla. Grabar y transcribir personas requiere permiso y cuidado de los datos. En la **clase 148** vas a usar LLMs sobre texto, que puede venir de estas transcripciones.

### Practicá antes de los ejercicios

Respondé sin mirar; las respuestas están abajo.

1. ¿Cuántas muestras tienen 30 s a 16 kHz?
2. ¿Qué escribe `task="translate"` con audio en español?
3. Referencia de 10 palabras, 1 sustitución y 1 borrado: ¿WER?
4. ¿Por qué se solapan las ventanas?

**Respuestas**

1. 480.000.
2. Texto en inglés.
3. 0.20.
4. Para no perder palabras cortadas en los bordes.

### Ideas para llevarte

- El audio se transforma en un espectrograma log-mel.
- Encoder que escucha, decoder que escribe.
- `translate` solo va hacia el inglés.
- WER cuenta errores, no su gravedad.
- Silencios y timestamps se verifican.

## 📖 Definiciones y características

- **Whisper**: encoder-decoder Transformer entrenado en 680k horas multi-lenguaje.
- **`pipeline('automatic-speech-recognition')`**: API HF más simple.
- **Distil-Whisper**: destillación 4× más rápida; calidad casi igual.
- **WER (Word Error Rate)**: métrica estándar ASR.
- **Timestamps**: por segmento (default) o por word (con flag).

## 📂 Dataset / recursos

- Cualquier audio: voz, podcasts, llamadas.
- HuggingFace: `openai/whisper-large-v3`, `distil-whisper/distil-large-v3`.
- Librerías: `transformers`, `torch`, `librosa` (procesamiento audio).

## 🧪 Ejercicios

1. **Transcripción básica**: cargar `pipeline('automatic-speech-recognition', model='openai/whisper-base')`; pasar un audio.
2. **Multilenguaje**: audio en español → transcribir; verificar.
3. **Traducción**: `pipe(audio, generate_kwargs={'task': 'translate'})` → texto en inglés.
4. **Timestamps**: `pipe(audio, return_timestamps='word')` → palabras con start/end seconds.
5. **Distil-Whisper**: comparar tiempo y WER vs full Whisper.

## 📝 Homework verificable

Sistema de subtítulos:

1. Audio de 5-10 min (clase grabada, podcast).
2. Whisper-large-v3 con `return_timestamps='word'`.
3. Generar SRT (formato subtítulos) a partir del output.
4. Verificar manualmente la calidad en 1 minuto random.

**Criterio de aceptación**: SRT bien formado; timestamps razonables; ≥ 90 % de palabras correctas.

## ⚠️ Errores comunes

| Síntoma / mensaje | Causa y cómo arreglar |
|---|---|
| Audio en formato no soportado | Whisper espera 16kHz mono. **Fix**: `librosa.load(path, sr=16000)`. |
| Lento en CPU | Whisper-large es big. **Fix**: `medium` o distil-whisper en CPU. |
| OOM en GPU | **Fix**: `chunk_length_s=30` para procesar por chunks. |
| Hallucinations en silencios | Whisper a veces "inventa" texto en silencio. **Fix**: usar VAD (Voice Activity Detection) primero. |
| Idioma detectado mal | **Fix**: `generate_kwargs={'language': 'es'}` explícito. |

## ❓ Preguntas frecuentes

**❓ Whisper vs Google STT / Azure?**

Whisper es **gratis** y open. Calidad comparable o mejor en muchos idiomas. Google/Azure mejor en real-time streaming.

**❓ Distil-Whisper cuándo?**

Cuando latencia importa o tenés CPU. Calidad ~1-2 WER points peor que full Whisper-large. Worth it.

**❓ Diarization (multiple speakers)?**

Whisper NO la hace. Combinar con `pyannote.audio`.

**❓ Real-time streaming?**

Whisper es batch (audio completo). Para streaming: `faster-whisper` con VAD, procesando fragmentos. **insanely-fast-whisper** acelera el procesamiento por lotes; no es streaming.

**❓ Hallucination prevention?**

`condition_on_previous_text=False`, temperature alta cuando no hay confianza, VAD para skip silencios.

## 🔗 Referencias

- Radford et al. (2022), *Robust Speech Recognition via Large-Scale Weak Supervision*, OpenAI.
- [Whisper repo](https://github.com/openai/whisper).
- [Distil-Whisper](https://github.com/huggingface/distil-whisper).
- [Insanely Fast Whisper](https://github.com/Vaibhavs10/insanely-fast-whisper).

## 📥 Material descargable

- 📄 [Guía explicativa (PDF)](./clase-147-whisper-asr-audio-transcripcion-traduccion-guia-explicativa.pdf) — versión imprimible con todo el contenido de la clase.
- 🎞️ [Presentación (PPTX)](./clase-147-whisper-asr-audio-transcripcion-traduccion-presentacion.pptx) — deck PowerPoint listo para proyectar en clase.
- 🧮 [Notebook ejecutable (.ipynb)](./notebook.ipynb) — abrilo desde el laboratorio del programa o desde Jupyter.

## ➡️ Siguiente clase

[Clase 148 — LLMs aplicados: fine-tuning, prompting (+ LoRA / QLoRA, DPO, vLLM)](../148-llms-aplicados-fine-tuning-prompting/README.md)
