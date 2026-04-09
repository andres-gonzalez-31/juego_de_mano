# 🖐️✌️✊ gestor de movimiento de mano: piedra, papel, tijera

Este proyecto es una aplicación de **Visión Artificial** desarrollada en Python que permite la interacción humano-computadora en tiempo real. Utilizando redes neuronales para la detección de puntos clave en la mano, el sistema es capaz de interpretar los gestos clásicos del juego "Piedra, Papel o Tijera".

---

## 📖 Descripción del Proyecto

El objetivo principal de este proyecto es demostrar cómo la Inteligencia Artificial puede facilitar interfaces de usuario naturales. En lugar de usar periféricos tradicionales (mouse o teclado), el usuario interactúa directamente con la cámara de su computador.

El sistema procesa el flujo de video en vivo para identificar la estructura ósea de la mano, calcula la posición de los dedos y clasifica el gesto en una de las tres categorías del juego, mostrando una respuesta visual inmediata en pantalla.

### 🎯 Objetivos
*   **Detección Precisa:** Identificar la mano y sus 21 puntos clave (landmarks) incluso en condiciones de movimiento.
*   **Clasificación en Tiempo Real:** Diferenciar entre Piedra, Papel y Tijeras con baja latencia.
*   **Interacción Intuitiva:** Proporcionar retroalimentación visual al usuario para una experiencia fluida.

---

## 🧠 ¿Cómo funciona? (La Lógica detrás)

El proyecto utiliza **m3diAqipe Hands**, un framework de Google que emplea aprendizaje profundo para localizar 21 coordenadas 3D en la mano.

### La lógica de los gestos:
Para determinar qué figura está haciendo el usuario, el programa analiza la relación entre las puntas de los dedos y sus articulaciones inferiores:

1.  **Papel (🤚):** Se detecta cuando los 5 dedos están extendidos (la coordenada Y de la punta es menor que la de su nudillo base).
2.  **Tijeras (✌️):** Se detecta cuando solo los dedos índice y corazón están extendidos, mientras que el anular y el meñique permanecen cerrados.
3.  **Piedra (✊):** Se detecta cuando todos los dedos principales están contraídos hacia la palma de la mano.

---

## 🚀 Características Técnicas

*   **Procesamiento de Imagen:** Uso de OpenCV para captura y manipulación de frames.
*   **IA y ML:** Implementación de MediaPipe para el seguimiento (tracking) de manos.
*   **Arquitectura:** Código organizado bajo el paradigma de **Programación Orientada a Objetos (POO)** para facilitar su mantenimiento y escalabilidad.
*   **Interfaz:** Superposición de texto y gráficos (HUD) sobre el video en tiempo real.

---

## 🛠️ Instalación y Uso

### Requisitos Previos
*   Python 3.11 o superior.
*   Cámara web funcional.

### Paso a paso
1.  **Clonar el repositorio:**
    ```bash
    git clone https://github.com/RojasDaniel3/juego_de_mano.git
    cd juego_de_mano
    ```

2.  **Configurar el entorno virtual:**
    ```bash
    python -m venv .venv
    # Activar en Windows:
    .venv\Scripts\activate
    ```

3.  **Instalar dependencias:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Ejecutar la aplicación:**
    ```bash
    python main.py
    ```

---

## 🎮 Interacción con el Usuario

Cuando ejecutes el programa:
1.  Se abrirá una ventana mostrando la señal de tu cámara web.
2.  **Entrada:** Debes colocar tu mano frente a la cámara. El sistema dibujará automáticamente un "esqueleto" sobre tu mano.
3.  **Procesamiento:** Haz un gesto (cierra el puño, extiende la mano o haz la señal de paz).
4.  **Salida:** En la esquina superior izquierda aparecerá un banner negro con el nombre del gesto detectado y su respectivo emoji en un tamaño legible.
5.  **Cierre:** Presiona la tecla **'q'** para detener la cámara y cerrar la aplicación de forma segura.

---

## 📈 Próximas Mejoras (Roadmap)
*   [ ] Agregar un contador de puntos (Usuario vs. Computadora).
*   [ ] Implementar efectos visuales (partículas) cuando se detecte un gesto.
*   [ ] Crear una interfaz gráfica (GUI) más avanzada usando PySide o Tkinter.
*   [ ] Añadir sonidos al detectar cada figura.

---



