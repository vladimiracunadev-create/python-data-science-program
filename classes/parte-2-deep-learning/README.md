# Parte 2 — Deep Learning — Keras, TensorFlow, Transformers, RL y Despliegue

> [⬅️ Volver al programa](../../README.md) · [📚 Índice completo](../README.md) · [⏮️ Parte anterior](../parte-1-machine-learning-clasico/README.md) · [⏭️ Parte siguiente](../parte-3-estadistica-inferencial/README.md)

**75 clases** · ~17–19 semanas · ✅ Contenido completo (expansión 2026: PyTorch dedicado, Lion/Sophia, Stochastic Depth, SAM/YOLOv11, CLIP/Whisper, LoRA/DPO/vLLM, MCP, agentes, eval, SDXL, ONNX, JAX, Flash Attention)

**Fuente principal:** **Géron** ([*Hands-On ML*, 3ª ed.](https://www.oreilly.com/library/view/hands-on-machine-learning/9781098125967/)) — capítulos 10–19. Complementado con **Howard & Gugger** (*Deep Learning for Coders with fastai & PyTorch*), **Prince** (*Understanding Deep Learning*, 2024), papers seminales de Transformers/LLMs y documentación oficial de PyTorch, Hugging Face, JAX y ONNX.

Cada clase tiene su `README.md` con objetivo, resultados de aprendizaje verificables, dataset recomendado, 5 ejercicios y homework con criterio de aceptación. Todas las 75 clases incluyen las tres secciones del patrón pedagógico v2.2.0:

- **📖 Definiciones y características** — términos técnicos con explicación y características clave.
- **⚠️ Errores comunes** — tabla de síntomas/mensajes con causa y solución concretas (CUDA OOM, NaN loss, gradient explosion, etc.).
- **❓ Preguntas frecuentes** — FAQs auténticas que aparecen al estudiar cada tema.

**📌 Cobertura moderna (audit 2026) — 19 clases dedicadas:**

Todos los temas modernos ahora son clases independientes con patrón completo + ejercicios + homework:

- Clase **106** → Ray Tune: HPO distribuido y a escala (ASHA, PBT).
- Clase **114** → Optimizadores modernos: Lion, Sophia, Schedule-Free.
- Clase **117** → Regularización moderna: Stochastic Depth, DropPath, LayerDrop.
- Clase **122** / **123** → PyTorch fundamentos + PyTorch Lightning.
- Clase **133** → Segment Anything (SAM / SAM 2).
- Clase **134** → YOLOv11 práctico (detección, segmentación, pose, tracking).
- Clase **144** → Flash Attention v2/v3, RoPE, GQA (motor de LLMs modernos).
- Clase **146** → CLIP / SigLIP: multimodal embeddings.
- Clase **147** → Whisper: ASR, transcripción, traducción de audio.
- Clase **149** → LoRA / QLoRA: fine-tuning eficiente de LLMs.
- Clase **150** → DPO y RLHF: alineamiento de LLMs.
- Clase **151** → vLLM y TGI: serving de LLMs en producción.
- Clase **153** → MCP (Model Context Protocol).
- Clase **154** → Agentes: tool use, ReAct, multi-agent.
- Clase **155** → LLM Evaluation: MMLU, MT-Bench, LLM-as-judge.
- Clase **160** → Stable Diffusion XL + ControlNet en profundidad.
- Clase **167** → ONNX y ONNX Runtime: portabilidad e inference optimizada.
- Clase **173** → JAX y Flax: stack moderno de Google.

---

## 🎯 ¿De qué trata esta parte?

La parte **más extensa** del programa. Va desde una sola neurona hasta Transformers, LLMs, modelos de difusión, reinforcement learning y despliegue. El énfasis está en **entender qué hace cada bloque** (no solo en copiar `model.fit`): por qué una red aprende, por qué a veces no, y qué cambia cada técnica. Si es tu primera vez, empezá por [Antes de empezar](#-antes-de-empezar).

## 🧩 Problemas que resuelve

- Entrenar una red neuronal desde cero (MLP) y explicar la matemática del backpropagation.
- Diagnosticar y resolver vanishing/exploding gradients con inicialización, BatchNorm y activaciones modernas.
- Hacer transfer learning con CNNs preentrenadas para visión o con LLMs para texto.
- Construir un pipeline de datos eficiente con tf.data + TFRecord para entrenar sobre datasets que no caben en RAM.
- Implementar arquitecturas modernas: ResNet, EfficientNet, ViT, BERT, GPT, modelos de difusión.
- Usar Hugging Face Transformers para tareas reales (clasificación, NER, generación, embeddings).
- Construir un sistema RAG básico sobre documentos propios.
- Desplegar un modelo entrenado a producción (TF Serving + gRPC, Vertex AI, TF Lite móvil, navegador con TF.js).

## 🎓 Resultados de aprendizaje

Al finalizar esta parte, el estudiante podrá:

- Entrenar y serializar un modelo de visión que supere baseline en un dataset propio.
- Hacer fine-tuning de un Transformer pequeño para clasificación o generación.
- Construir un mini-RAG con embeddings + retriever + LLM sobre un corpus de ~1000 documentos.
- Servir un modelo entrenado vía API en una GPU y medir su latencia.
- Explicar el tradeoff entrenamiento/serving para CNN vs ViT vs LLM para un caso concreto.

## 🧭 Antes de empezar

**¿Qué es esto, en una frase?** Deep learning es machine learning con redes neuronales de muchas capas, que aprenden por sí solas qué rasgos mirar en datos como imágenes, texto o audio.

Pensá en reconocer un gato en una foto. En la Parte 1 trabajabas con columnas ya definidas (superficie, barrio); acá solo hay miles de píxeles, y ninguno dice «gato» por separado. La red arma la respuesta por etapas: las primeras capas detectan bordes, las siguientes texturas y partes (una oreja, un ojo) y las últimas el animal entero. Nadie programa esas etapas: salen de ajustar millones de números con ejemplos.

**Vocabulario mínimo**

| Término | Significado | En el ejemplo |
|---|---|---|
| Neurona | Suma ponderada de entradas seguida de una función | Responde a un trazo |
| Capa | Grupo de neuronas que trabajan en paralelo | Detectores de bordes |
| Peso | Número que la red ajusta al aprender | Cuánto importa cada píxel |
| Activación | Función que permite aprender relaciones no lineales | ReLU |
| Loss | Medida del error que se quiere reducir | Dijo «perro» y era gato |
| Gradiente | En qué dirección cambiar cada peso | La corrección |
| Época | Una pasada por todos los datos de entrenamiento | Ver todas las fotos una vez |
| Inferencia | Usar la red ya entrenada | Clasificar una foto nueva |
| Fine-tuning | Reajustar una red preentrenada a tu tarea | Partir de una que ya ve formas |

**Qué conviene traer:** Python y NumPy ([Parte 0](../parte-0-prerrequisitos/README.md)) y, de la [Parte 1](../parte-1-machine-learning-clasico/README.md), train/validación/test, overfitting, métricas, regresión logística y gradient descent. Para los entrenamientos pesados ayuda una GPU, propia o en la nube.

### El ciclo de entrenamiento

![Ciclo de entrenamiento: lote, forward, loss, backpropagation y optimizador](img/ciclo.svg)

Casi toda la parte mejora algún paso de este ciclo: cómo llegan los datos, qué forma tiene la red, que los gradientes no se pierdan o cómo se ajustan los pesos.

### Qué arquitectura mirar primero

![Mapa de decisión entre tipo de problema y familia de redes](img/mapa-arquitecturas.svg)

Es un punto de partida, no una regla: en datos tabulares los ensembles de árboles de la Parte 1 suelen ser un rival muy fuerte, y los Transformers también se usan en imágenes y audio.

## 🗺️ Recorrido clase por clase

![Los nueve bloques de la Parte 2 y sus clases](img/recorrido.svg)

Los bloques 1 a 3 son la base de todo lo demás. En cada clase se indica **qué pregunta responde**.

### Bloque 1 · Primeras redes

De una sola neurona a modelos completos en Keras, con la forma de guardarlos y ajustarlos.

| Clase | Qué vas a entender |
|---|---|
| [**100** Perceptrón, MLP y backpropagation](100-perceptron-mlp-y-backpropagation/README.md) | ¿Qué hace una neurona y por qué una sola no alcanza? Apila capas y calcula gradientes con la regla de la cadena. |
| [**101** Regresión y clasificación con MLP](101-regresion-y-clasificacion-con-mlp/README.md) | ¿Qué salida y qué loss uso? Depende de si predecís un número, un sí o no, o una entre varias clases. |
| [**102** Keras Sequential](102-keras-sequential-api/README.md) | ¿Cómo armo una red en pocas líneas? Capas en fila, compilar, entrenar y evaluar. |
| [**103** Functional API y Subclassing](103-keras-functional-api-y-subclassing/README.md) | ¿Y si la red tiene ramas, varias entradas o lógica propia? Dos formas más flexibles de definirla. |
| [**104** Callbacks y TensorBoard](104-callbacks-tensorboard-guardar-restaurar-modelos/README.md) | ¿Cómo vigilo y no pierdo un entrenamiento? Frenar a tiempo, guardar el mejor modelo, graficar y restaurar. |
| [**105** Keras Tuner](105-keras-tuner/README.md) | ¿Cuántas capas, neuronas o qué learning rate? Búsqueda sistemática, con Optuna y Ray Tune como alternativas. |
| [**106** Ray Tune](106-ray-tune-hpo-distribuido/README.md) | ¿Y si cada prueba tarda horas? Corre muchas en paralelo y corta temprano las que van mal. |

### Bloque 2 · Entrenar redes profundas

Con muchas capas el ciclo se vuelve frágil. Este bloque explica por qué falla y qué lo estabiliza.

| Clase | Qué vas a entender |
|---|---|
| [**107** Gradientes que se desvanecen o explotan](107-vanishing-exploding-gradients/README.md) | ¿Por qué la red no aprende? Al atravesar capas el gradiente puede hacerse casi cero o enorme. |
| [**108** Inicialización](108-inicializacion-glorot-he/README.md) | ¿Con qué pesos empiezo? Glorot y He mantienen estable la escala de las señales. |
| [**109** Activaciones](109-activaciones-relu-elu-gelu-swish-mish/README.md) | ¿Qué función pongo entre capas? ReLU, sus variantes, GELU, Swish y Mish. |
| [**110** Batch y Layer Normalization](110-batch-normalization-layer-normalization/README.md) | ¿Cómo mantener las señales en un rango sano? Normaliza por lote o por ejemplo. |
| [**111** Gradient clipping](111-gradient-clipping/README.md) | ¿Cómo evito un salto enorme? Se recorta el gradiente antes de actualizar. |
| [**112** Transfer learning](112-transfer-learning-unsupervised-pretraining/README.md) | ¿Y si tengo pocos datos? Partís de una red preentrenada y adaptás sus últimas capas. |
| [**113** Optimizadores](113-optimizadores-momentum-nesterov-adagrad-rmsprop-adam-adamw/README.md) | ¿Cómo se usa el gradiente? De momentum a Adam y AdamW: velocidad acumulada y pasos adaptativos. |
| [**114** Optimizadores modernos](114-optimizadores-modernos-lion-sophia/README.md) | ¿Cuándo probar Lion, Sophia o Schedule-Free? Qué cambian y qué cuesta adoptarlos. |
| [**115** Learning rate scheduling](115-learning-rate-scheduling/README.md) | ¿Conviene un paso fijo? Se cambia durante el entrenamiento: decaimiento, coseno y warmup. |
| [**116** Regularización](116-regularizacion-l1-l2-dropout-max-norm-mc-dropout/README.md) | ¿Cómo frenar el overfitting en redes? Penalizaciones, dropout, max-norm y estimación de incertidumbre. |
| [**117** Regularización por bloques](117-stochastic-depth-droppath-layerdrop/README.md) | ¿Y en redes muy profundas? Se apagan al azar capas o caminos enteros. |

### Bloque 3 · Herramientas: TensorFlow, PyTorch y datos

Bajar un nivel: controlar los cálculos, escribir tu propio ciclo y alimentar la GPU sin que espere.

| Clase | Qué vas a entender |
|---|---|
| [**118** Tensores y variables](118-tensorflow-tensores-variables-operaciones/README.md) | ¿Qué hay debajo de Keras? Los arreglos de TensorFlow y sus operaciones. |
| [**119** Componentes a medida](119-losses-metricas-capas-modelos-custom/README.md) | ¿Y si lo que necesito no viene incluido? Losses, métricas, capas y modelos propios. |
| [**120** Funciones y grafos](120-funciones-y-grafos-autograph/README.md) | ¿Qué hace `@tf.function`? Convierte Python en un grafo más rápido, con algunas trampas. |
| [**121** Custom training loops](121-custom-training-loops/README.md) | ¿Cómo controlo cada paso? Escribís el ciclo con `GradientTape` y lo comparás con PyTorch. |
| [**122** PyTorch fundamentos](122-pytorch-fundamentos-tensores-autograd/README.md) | ¿Cómo se hace lo mismo en PyTorch? Tensores, autograd, `nn.Module` y `DataLoader`. |
| [**123** PyTorch Lightning](123-pytorch-lightning-trainer-distribuido/README.md) | ¿Cómo quitar código repetido? Un `Trainer` se ocupa del ciclo, los registros y la distribución. |
| [**124** tf.data](124-tf-data-api/README.md) | ¿Cómo cargar datos sin frenar la GPU? Transformar, mezclar, agrupar en lotes y adelantar trabajo. |
| [**125** TFRecord](125-tfrecord/README.md) | ¿Cómo guardar datos que no caben en memoria? Un formato binario que se lee por partes. |
| [**126** Capas de preprocesamiento](126-keras-preprocessing-layers/README.md) | ¿Cómo evitar que producción prepare distinto los datos? La preparación viaja dentro del modelo. |
| [**127** TensorFlow Datasets](127-tensorflow-datasets-tfds/README.md) | ¿Dónde consigo datos de referencia? Catálogos listos de TFDS y Hugging Face. |

### Bloque 4 · Visión por computadora

En una imagen importa la vecindad. Las redes convolucionales la aprovechan reutilizando los mismos filtros en toda la foto.

| Clase | Qué vas a entender |
|---|---|
| [**128** Convoluciones](128-capas-convolucionales-filtros-feature-maps/README.md) | ¿Cómo mira una red una imagen? Filtros pequeños que se deslizan y producen mapas de rasgos. |
| [**129** Pooling](129-pooling/README.md) | ¿Cómo reducir tamaño sin perder lo esencial? Resume zonas vecinas. |
| [**130** Arquitecturas CNN](130-arquitecturas-cnn-lenet-alexnet-vgg-googlenet-resnet-xception-senet-ef/README.md) | ¿Qué aportó cada red famosa? De LeNet a ResNet, EfficientNet y ConvNeXt. |
| [**131** Transfer learning en visión](131-transfer-learning-con-cnns-preentrenadas/README.md) | ¿Cómo adaptar una CNN preentrenada? Aumento de datos y fine-tuning por etapas. |
| [**132** Detección y segmentación](132-localizacion-deteccion-yolo-faster-r-cnn-segmentacion-semantica/README.md) | ¿Dónde está cada objeto? Cajas y máscaras: Faster R-CNN, YOLO y DETR. |
| [**133** Segment Anything](133-segment-anything-sam-sam2/README.md) | ¿Puedo segmentar sin entrenar? SAM recibe un punto o una caja y devuelve la máscara. |
| [**134** YOLOv11](134-yolov11-deteccion-segmentacion-practica/README.md) | ¿Cómo llevarlo a la práctica? Detección, segmentación, pose y seguimiento, con exportación. |

### Bloque 5 · Secuencias y atención

En texto, audio o series el orden importa. Primero se recorre paso a paso con memoria; después la atención permite mirar toda la secuencia a la vez.

| Clase | Qué vas a entender |
|---|---|
| [**135** Redes recurrentes](135-rnns-neuronas-recurrentes-bptt/README.md) | ¿Cómo recuerda una red lo anterior? Un estado que pasa de un paso al siguiente. |
| [**136** Forecasting](136-forecasting-de-series-con-rnn/README.md) | ¿Sirven para predecir series? Ventanas, separación temporal y comparación con métodos simples. |
| [**137** LSTM y GRU](137-lstm-gru/README.md) | ¿Cómo recordar más lejos? Compuertas que deciden qué guardar y qué olvidar. |
| [**138** Conv1D y WaveNet](138-1d-cnns-y-wavenet/README.md) | ¿Hace falta recurrencia? Convoluciones sobre el tiempo, paralelizables. |
| [**139** Generación de texto](139-generacion-de-texto-char-rnn/README.md) | ¿Cómo escribe una red? Predice el siguiente carácter una y otra vez. |
| [**140** Análisis de sentimiento](140-analisis-de-sentimiento/README.md) | ¿Una opinión es positiva o negativa? Pipeline completo de texto a clase. |
| [**141** Encoder-decoder](141-encoder-decoder-para-traduccion/README.md) | ¿Cómo traducir frases de distinto largo? Una parte lee y otra escribe. |
| [**142** Atención](142-mecanismos-de-atencion/README.md) | ¿Qué palabras importan ahora? La red pondera toda la entrada en lugar de resumirla en un vector. |
| [**143** Transformers](143-transformers-arquitectura-bert-gpt/README.md) | ¿Qué son BERT y GPT? La arquitectura basada en atención y sus variantes. |
| [**144** Flash Attention, RoPE y GQA](144-flash-attention-rope-gqa-llm-engines/README.md) | ¿Cómo se vuelve eficiente? Menos memoria, posiciones mejor codificadas y caché más liviana. |

### Bloque 6 · LLMs y aplicaciones

Normalmente no se entrena un modelo gigante desde cero: se toma uno ya entrenado y se lo usa, adapta, conecta, evalúa y sirve.

| Clase | Qué vas a entender |
|---|---|
| [**145** Hugging Face](145-hugging-face-transformers-uso-practico/README.md) | ¿Cómo uso un modelo ya entrenado? `pipeline`, tokenizador, modelo y `Trainer`. |
| [**146** CLIP y SigLIP](146-clip-siglip-multimodal-embeddings/README.md) | ¿Cómo comparar imágenes con texto? Ambos se representan en un mismo espacio. |
| [**147** Whisper](147-whisper-asr-audio-transcripcion-traduccion/README.md) | ¿Cómo pasar audio a texto? Transcripción, traducción al inglés y marcas de tiempo. |
| [**148** LLMs aplicados](148-llms-aplicados-fine-tuning-prompting/README.md) | ¿Prompting o fine-tuning? Panorama de cómo usar, adaptar y servir un modelo. |
| [**149** LoRA y QLoRA](149-lora-qlora-fine-tuning-eficiente/README.md) | ¿Cómo afinar con poca GPU? Se entrena solo una pequeña parte añadida. |
| [**150** DPO y RLHF](150-dpo-rlhf-alineamiento-de-llms/README.md) | ¿Cómo orientar las respuestas? Se entrena con preferencias entre alternativas. |
| [**151** vLLM y TGI](151-vllm-tgi-serving-llm-produccion/README.md) | ¿Cómo atender muchas peticiones? Lotes continuos, manejo de memoria y respuestas en streaming. |
| [**152** RAG y embeddings](152-rag-basico-y-embeddings/README.md) | ¿Cómo responder sobre mis documentos? Se buscan fragmentos relevantes y se entregan al modelo. |
| [**153** MCP](153-mcp-model-context-protocol/README.md) | ¿Cómo conectar un LLM con herramientas? Un protocolo común para datos y funciones. |
| [**154** Agentes](154-agentes-tool-use-react-multi-agent/README.md) | ¿Puede el modelo actuar en varios pasos? Decide, usa una herramienta, observa y continúa. |
| [**155** Evaluación de LLMs](155-llm-evaluation-mmlu-mtbench-llm-as-judge/README.md) | ¿Cómo sé si es bueno? Benchmarks, jueces automáticos y pruebas propias, con sus trampas. |

### Bloque 7 · Modelos generativos

Hasta acá el foco era predecir. Ahora se busca producir ejemplos nuevos parecidos a los datos.

| Clase | Qué vas a entender |
|---|---|
| [**156** Autoencoders](156-autoencoders-undercomplete-stacked-denoising-sparse/README.md) | ¿Cómo comprimir sin etiquetas? La red reconstruye su entrada pasando por una representación restringida. |
| [**157** VAE](157-variational-autoencoders-vae/README.md) | ¿Cómo generar a partir de esa representación? Se aprende un espacio continuo del que muestrear. |
| [**158** GANs](158-gans-dcgan-progressive-gan-stylegan/README.md) | ¿Y si dos redes compiten? Una genera y otra intenta detectar lo falso. |
| [**159** Difusión](159-modelos-de-difusion-ddpm-score-based/README.md) | ¿Cómo crear una imagen desde ruido? Se aprende a quitarlo paso a paso. |
| [**160** SDXL y ControlNet](160-stable-diffusion-xl-controlnet/README.md) | ¿Cómo controlar el resultado? Texto, planificadores de muestreo y guías de forma o pose. |

### Bloque 8 · Aprendizaje por refuerzo

No hay respuesta correcta por ejemplo: un agente actúa, recibe recompensas y mejora su estrategia. La clase 163 formaliza la teoría; si te cuesta la 162, leela antes.

| Clase | Qué vas a entender |
|---|---|
| [**161** RL y Gymnasium](161-rl-aprendizaje-por-recompensa-openai-gymnasium/README.md) | ¿Qué son agente, estado, acción y recompensa? Los primeros entornos de práctica. |
| [**162** Policy gradients](162-policy-gradients/README.md) | ¿Puede la red aprender directamente qué hacer? Refuerza las acciones que dieron más recompensa. |
| [**163** Procesos de decisión de Markov](163-markov-decision-processes/README.md) | ¿Cuál es la teoría detrás? Ecuación de Bellman e iteración de valores y políticas. |
| [**164** Q-learning y DQN](164-td-learning-q-learning-deep-q-networks/README.md) | ¿Cuánto vale cada acción? Se estima con una tabla o con una red. |
| [**165** A3C, PPO y SAC](165-rl-moderno-a3c-ppo-sac-vista-general/README.md) | ¿Qué se usa hoy? Vista general y criterios para elegir. |

### Bloque 9 · Producción y escala

Un modelo sirve cuando alguien puede usarlo: en un servidor, un teléfono o un navegador. Y cuando una sola máquina no alcanza para entrenarlo.

| Clase | Qué vas a entender |
|---|---|
| [**166** TF Serving y gRPC](166-tf-serving-grpc/README.md) | ¿Cómo expongo el modelo como servicio? API, versiones y lotes. |
| [**167** ONNX Runtime](167-onnx-onnx-runtime-portabilidad/README.md) | ¿Cómo ejecutarlo fuera de su framework? Un formato intermedio portable. |
| [**168** Vertex AI](168-despliegue-en-vertex-ai/README.md) | ¿Y si no quiero administrar servidores? Despliegue gestionado en la nube. |
| [**169** TF Lite](169-tf-lite-mobile-embedded/README.md) | ¿Cómo llevarlo a un móvil o dispositivo pequeño? Conversión y cuantización. |
| [**170** TensorFlow.js](170-tensorflow-js-navegador/README.md) | ¿Puede correr en el navegador? Inferencia en el equipo del usuario. |
| [**171** GPU](171-aceleracion-con-gpu/README.md) | ¿Cómo aprovecho el hardware? Configuración, precisión mixta y perfilado. |
| [**172** tf.distribute](172-entrenamiento-multi-dispositivo-tf-distribute/README.md) | ¿Cómo repartir el entrenamiento? Varias GPUs o varias máquinas. |
| [**173** JAX y Flax](173-jax-flax-fundamentos/README.md) | ¿Qué otra forma de programar redes hay? Funciones que se transforman: gradiente, compilación y vectorización. |
| [**174** Entrenamiento a escala](174-entrenamiento-a-escala-con-vertex-ai/README.md) | ¿Cómo lanzar trabajos grandes? Clusters bajo demanda en Vertex AI. |

### Cómo saber que podés avanzar

- Explicás con tus palabras el ciclo forward, loss, backpropagation y actualización.
- Mirando las curvas de entrenamiento y validación, distinguís overfitting de un entrenamiento que no aprende, y proponés qué cambiar.
- Elegís arquitectura, salida y loss según los datos, y justificás la elección frente a un baseline.
- Adaptás un modelo preentrenado de visión o texto y lo evaluás con datos que no vio.
- Decís cuándo usar prompting, RAG o fine-tuning.
- Guardás un modelo, lo cargás en otro proceso, lo servís y medís su latencia.

## 📚 Índice de clases (75)

- [100 — Perceptrón, MLP y backpropagation](100-perceptron-mlp-y-backpropagation/README.md)
- [101 — Regresión y clasificación con MLP](101-regresion-y-clasificacion-con-mlp/README.md)
- [102 — Keras Sequential API](102-keras-sequential-api/README.md)
- [103 — Keras Functional API y Subclassing](103-keras-functional-api-y-subclassing/README.md)
- [104 — Callbacks, TensorBoard, guardar/restaurar modelos](104-callbacks-tensorboard-guardar-restaurar-modelos/README.md)
- [105 — Keras Tuner (+ Optuna, Ray Tune)](105-keras-tuner/README.md)
- [106 — Ray Tune: HPO distribuido y a escala](106-ray-tune-hpo-distribuido/README.md)
- [107 — Vanishing/exploding gradients](107-vanishing-exploding-gradients/README.md)
- [108 — Inicialización (Glorot, He)](108-inicializacion-glorot-he/README.md)
- [109 — Activaciones: ReLU, ELU, GELU, Swish, Mish](109-activaciones-relu-elu-gelu-swish-mish/README.md)
- [110 — Batch Normalization, Layer Normalization](110-batch-normalization-layer-normalization/README.md)
- [111 — Gradient clipping](111-gradient-clipping/README.md)
- [112 — Transfer learning, unsupervised pretraining](112-transfer-learning-unsupervised-pretraining/README.md)
- [113 — Optimizadores: Momentum, Nesterov, AdaGrad, RMSProp, Adam, AdamW (+ Lion, Sophia)](113-optimizadores-momentum-nesterov-adagrad-rmsprop-adam-adamw/README.md)
- [114 — Optimizadores modernos: Lion, Sophia, Schedule-Free](114-optimizadores-modernos-lion-sophia/README.md)
- [115 — Learning rate scheduling](115-learning-rate-scheduling/README.md)
- [116 — Regularización: L1/L2, dropout, max-norm, MC dropout (+ Stochastic Depth, DropPath)](116-regularizacion-l1-l2-dropout-max-norm-mc-dropout/README.md)
- [117 — Regularización moderna: Stochastic Depth, DropPath, LayerDrop](117-stochastic-depth-droppath-layerdrop/README.md)
- [118 — TensorFlow: tensores, variables, operaciones](118-tensorflow-tensores-variables-operaciones/README.md)
- [119 — Losses, métricas, capas, modelos custom](119-losses-metricas-capas-modelos-custom/README.md)
- [120 — Funciones y grafos (autograph)](120-funciones-y-grafos-autograph/README.md)
- [121 — Custom training loops (+ PyTorch & PyTorch Lightning)](121-custom-training-loops/README.md)
- [122 — PyTorch fundamentos: tensores, autograd, nn.Module](122-pytorch-fundamentos-tensores-autograd/README.md)
- [123 — PyTorch Lightning: Trainer, callbacks, distributed](123-pytorch-lightning-trainer-distribuido/README.md)
- [124 — tf.data API](124-tf-data-api/README.md)
- [125 — TFRecord](125-tfrecord/README.md)
- [126 — Keras preprocessing layers](126-keras-preprocessing-layers/README.md)
- [127 — TensorFlow Datasets (TFDS)](127-tensorflow-datasets-tfds/README.md)
- [128 — Capas convolucionales, filtros, feature maps](128-capas-convolucionales-filtros-feature-maps/README.md)
- [129 — Pooling](129-pooling/README.md)
- [130 — Arquitecturas CNN: LeNet, AlexNet, VGG, GoogLeNet, ResNet, Xception, SENet, EfficientNet, ConvNeXt](130-arquitecturas-cnn-lenet-alexnet-vgg-googlenet-resnet-xception-senet-ef/README.md)
- [131 — Transfer learning con CNNs preentrenadas](131-transfer-learning-con-cnns-preentrenadas/README.md)
- [132 — Localización, detección, segmentación (+ DETR, Segment Anything, YOLOv11)](132-localizacion-deteccion-yolo-faster-r-cnn-segmentacion-semantica/README.md)
- [133 — Segment Anything (SAM / SAM 2): foundation model para segmentación](133-segment-anything-sam-sam2/README.md)
- [134 — YOLOv11 práctico: detección, segmentación, pose, tracking](134-yolov11-deteccion-segmentacion-practica/README.md)
- [135 — RNNs: neuronas recurrentes, BPTT](135-rnns-neuronas-recurrentes-bptt/README.md)
- [136 — Forecasting de series con RNN](136-forecasting-de-series-con-rnn/README.md)
- [137 — LSTM, GRU](137-lstm-gru/README.md)
- [138 — 1D CNNs y WaveNet](138-1d-cnns-y-wavenet/README.md)
- [139 — Generación de texto char-RNN](139-generacion-de-texto-char-rnn/README.md)
- [140 — Análisis de sentimiento](140-analisis-de-sentimiento/README.md)
- [141 — Encoder-Decoder para traducción](141-encoder-decoder-para-traduccion/README.md)
- [142 — Mecanismos de atención](142-mecanismos-de-atencion/README.md)
- [143 — Transformers: arquitectura, BERT, GPT (+ Flash Attention, RoPE, GQA)](143-transformers-arquitectura-bert-gpt/README.md)
- [144 — Flash Attention v2/v3, RoPE, GQA: el motor de los LLMs modernos](144-flash-attention-rope-gqa-llm-engines/README.md)
- [145 — Hugging Face Transformers (uso práctico)](145-hugging-face-transformers-uso-practico/README.md)
- [146 — CLIP, SigLIP: multimodal embeddings (visión + texto)](146-clip-siglip-multimodal-embeddings/README.md)
- [147 — Whisper: ASR, transcripción, traducción de audio](147-whisper-asr-audio-transcripcion-traduccion/README.md)
- [148 — LLMs aplicados: fine-tuning, prompting (+ LoRA / QLoRA, DPO, vLLM)](148-llms-aplicados-fine-tuning-prompting/README.md)
- [149 — LoRA / QLoRA: fine-tuning eficiente de LLMs](149-lora-qlora-fine-tuning-eficiente/README.md)
- [150 — DPO y RLHF: alineamiento de LLMs](150-dpo-rlhf-alineamiento-de-llms/README.md)
- [151 — vLLM y TGI: serving de LLMs en producción](151-vllm-tgi-serving-llm-produccion/README.md)
- [152 — RAG básico y embeddings (+ hybrid search, re-ranking, MCP)](152-rag-basico-y-embeddings/README.md)
- [153 — MCP (Model Context Protocol): herramientas y datos para LLMs](153-mcp-model-context-protocol/README.md)
- [154 — Agentes: tool use, ReAct, multi-agent](154-agentes-tool-use-react-multi-agent/README.md)
- [155 — LLM Evaluation: MMLU, MT-Bench, LLM-as-judge, evals propios](155-llm-evaluation-mmlu-mtbench-llm-as-judge/README.md)
- [156 — Autoencoders: undercomplete, stacked, denoising, sparse](156-autoencoders-undercomplete-stacked-denoising-sparse/README.md)
- [157 — Variational Autoencoders (VAE)](157-variational-autoencoders-vae/README.md)
- [158 — GANs: DCGAN, Progressive GAN, StyleGAN](158-gans-dcgan-progressive-gan-stylegan/README.md)
- [159 — Modelos de difusión (+ Stable Diffusion XL, ControlNet, LCM)](159-modelos-de-difusion-ddpm-score-based/README.md)
- [160 — Stable Diffusion XL + ControlNet en profundidad](160-stable-diffusion-xl-controlnet/README.md)
- [161 — RL: aprendizaje por recompensa, Gymnasium (Farama)](161-rl-aprendizaje-por-recompensa-openai-gymnasium/README.md)
- [162 — Policy gradients](162-policy-gradients/README.md)
- [163 — Markov Decision Processes](163-markov-decision-processes/README.md)
- [164 — TD Learning, Q-Learning, Deep Q-Networks](164-td-learning-q-learning-deep-q-networks/README.md)
- [165 — RL moderno: A3C, PPO, SAC (vista general)](165-rl-moderno-a3c-ppo-sac-vista-general/README.md)
- [166 — TF Serving + gRPC (+ ONNX, TensorRT, vLLM/TGI)](166-tf-serving-grpc/README.md)
- [167 — ONNX y ONNX Runtime: portabilidad e inference optimizada](167-onnx-onnx-runtime-portabilidad/README.md)
- [168 — Despliegue en Vertex AI](168-despliegue-en-vertex-ai/README.md)
- [169 — TF Lite (mobile/embedded)](169-tf-lite-mobile-embedded/README.md)
- [170 — TensorFlow.js (navegador)](170-tensorflow-js-navegador/README.md)
- [171 — Aceleración con GPU](171-aceleracion-con-gpu/README.md)
- [172 — Entrenamiento multi-dispositivo, tf.distribute](172-entrenamiento-multi-dispositivo-tf-distribute/README.md)
- [173 — JAX y Flax: el stack moderno de Google para DL](173-jax-flax-fundamentos/README.md)
- [174 — Entrenamiento a escala con Vertex AI](174-entrenamiento-a-escala-con-vertex-ai/README.md)

## 📥 Material descargable — parte completa

Materiales consolidados con TODAS las clases de esta parte (útiles para revisar offline o imprimir el bloque entero):

- 📄 [Guía PDF — parte completa](../../docs/pdfs/parts/parte-2-deep-learning-completa.pdf) — todas las clases concatenadas con headings demoteados.
- 🎞️ [Presentación PPTX — parte completa](../../docs/presentaciones/parts/parte-2-deep-learning-completa.pptx) — portada + TOC + slides de cada clase.

---

> [⬅️ Volver al programa](../../README.md) · [📚 Índice completo](../README.md) · [⏮️ Parte anterior](../parte-1-machine-learning-clasico/README.md) · [⏭️ Parte siguiente](../parte-3-estadistica-inferencial/README.md)
