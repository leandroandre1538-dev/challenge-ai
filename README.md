# Meeting Commitments Extractor (AI Fullstack Challenge)

Este proyecto es un script robusto en Python enfocado en procesar transcripciones de reuniones utilizando Modelos de Lenguaje (LLMs) con Groq (llama-3.3-70b-versatile). Extrae formato exacto con Tool Calling, mitiga ataques de *Prompt Injection* (Guardrails semánticos) y persiste la información emulando una base de datos NoSQL con arquitectura Single-Table Design.

### En el archivo config.py se encuentra la transcripción del meeting.

## Setup en 3 pasos

### 1. Clonar y crear entorno virtual

git clone https://github.com/leandroandre1538-dev/challenge-ai.git
cd challenge-ai

### 2. Instalar dependencias 

pip install -r requirements.txt

### 3. Añade tu archivo .env en la raíz del proyecto
## solo debemos tener la variable 
GROQ_API_KEY

### 4. Ejecutar el orquestador principal

python main.py


### 5. Verificación de cómo debe ser una salida exitosa
## Estoy dejando una imagen en la raiz del proyecto para que se vea como se mostraría el output exitoso, la imagen tiene el nombre "success_case.png"