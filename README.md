🧠 Memory Visualizer

    Repositorio oficial de mi Tesis de Grado

    Investigación comparativa sobre la gestión de memoria en lenguajes de programación.

📖 Descripción

Este proyecto contiene una herramienta experimental diseñada para medir empíricamente el costo oculto de las abstracciones de software. El repositorio se divide en un módulo:

    Monitor de Recursos (Performance): Un script en Python (memory-visualizer.py) que genera gráficos en tiempo real sobre el consumo de RAM (RSS/VMS), uso de CPU e hilos de cualquier proceso en Linux.

🚀 Características

    Visualización de Métricas: Generación automática de gráficos de rendimiento usando matplotlib.

    Comparativa Multi-lenguaje: Scripts de estrés de memoria para cualquier lenguaje

🛠️ Requisitos Previos

El proyecto está diseñado para correr en entornos Linux (Probado en Pop!_OS / Ubuntu).
Bash

# Instalar dependencias para el monitor (Python)
pip3 install matplotlib psutil

💻 Uso
1. Monitor de Rendimiento

Para medir cualquier comando y generar un reporte gráfico:
Bash

# Sintaxis: python3 memory-visualizer.py <comando_a_medir>

# Ejemplo midiendo Java (recuerda compilar primero con javac)
python3 memory-visualizer.py java TestJava

# Ejemplo midiendo un binario de C
python3 memory-visualizer.py ./test_c_memory

El script generará automáticamente una imagen reporte_nombre.png con los gráficos de RAM, CPU e Hilos.

📄 Licencia

Este proyecto está bajo la Licencia MIT. Eres libre de usarlo, modificarlo y distribuirlo.
---------------------------------------------------------------------------------------------
Autor: Lautaro Emalhao
---------------------------------------------------------------------------------------------

🧠 Memory Visualizer

    Official repository of my Bachelor's Thesis

    Comparative research on memory management in programming languages.

📖 Description

This project contains an experimental tool designed to empirically measure the hidden cost of software abstractions. The repository focuses on the following module:

    Resource Monitor (Performance): A Python script (memory-visualizer.py) that generates real-time graphs regarding RAM consumption (RSS/VMS), CPU usage, and thread count for any process in Linux.

🚀 Features

    Metrics Visualization: Automatic generation of performance graphs using matplotlib.

    Multi-language Comparison: Capable of measuring memory stress scripts for any programming language.

🛠️ Prerequisites

The project is designed to run in Linux environments (Tested on Pop!_OS / Ubuntu).
Bash

# Install dependencies for the monitor (Python)
pip3 install matplotlib psutil

💻 Usage
1. Performance Monitor

To measure any command and generate a graphical report:
Bash

# Syntax: python3 memory-visualizer.py <command_to_measure>

# Example measuring Java (remember to compile with javac first)
python3 memory-visualizer.py java TestJava

# Example measuring a C binary
python3 memory-visualizer.py ./test_c_memory

The script will automatically generate an image named reporte_name.png containing the RAM, CPU, and Threads graphs.
📄 License

This project is licensed under the MIT License. You are free to use, modify, and distribute it.
------------------------------------------------------------------------------------------------
Author: Lautaro Emalhao
