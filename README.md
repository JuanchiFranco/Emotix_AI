# Detector de Emociones con Inteligencia Artificial

Este es un proyecto desarrollado en Python que captura el video de la cámara web en tiempo real y utiliza Inteligencia Artificial para detectar rostros y analizar:
- Emoción dominante (feliz, triste, enojado, neutral, sorpresa, etc.)
- Edad estimada
- Género

Para hacer la interfaz visualmente atractiva, el programa superpone un **Emoji** sobre el rostro de la persona reflejando la emoción que se está detectando, junto a su información general en una etiqueta al estilo de un rectángulo delimitador.

## Arquitectura del Proyecto

El proyecto está diseñado de forma modular para ser fácilmente escalable y mantener la fluidez del video (evitando congelamientos) haciendo uso de concurrencia (`threading`) para el procesamiento pesado de la IA.

```text
movementDetect/
├── core/
│   ├── __init__.py
│   ├── face_analyzer.py    # Se encarga de la lógica de DeepFace e hilos (threading).
│   └── ui_drawer.py        # Se encarga de usar OpenCV y Pillow para dibujar Emojis y texto.
├── main.py                 # Orquestador del programa y bucle principal de la cámara.
└── README.md
```

## Requisitos y Dependencias

- Python 3.x
- Una cámara web conectada y funcional
- Fuente Windows Emoji (El código utiliza `seguiemj.ttf` que viene por defecto en Windows)

Las dependencias principales utilizadas en el proyecto son:
- `opencv-python`
- `deepface`
- `tf-keras`
- `Pillow`

Para instalar todas las dependencias en tu entorno virtual, asegúrate de tener el entorno activado y ejecuta:
```bash
pip install opencv-python deepface tf-keras pillow
```

## Modo de Uso

Para iniciar la detección, simplemente ejecuta el archivo principal desde tu terminal:

```bash
python main.py
```

### Notas Importantes
- **Primera Ejecución**: La primera vez que corras el script, la librería `deepface` descargará automáticamente los pesos de los modelos de IA preentrenados (para rostros, género, edad y emociones). Puede tomar un par de minutos dependiendo de la velocidad de tu internet, pero **solo ocurrirá una vez**. Las siguientes ejecuciones iniciarán de manera instantánea.
- **Salir de la App**: Para detener el programa de forma segura y cerrar la ventana, asegúrate de estar posicionado sobre la ventana de video y presiona la tecla **ESC**.
