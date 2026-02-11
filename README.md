# 💰 WhatsApp AI Financial Assistant (Local LLM + SQLite)

Este proyecto conecta:

-   ✅ LLM local (Mistral 7B Instruct con llama.cpp)
-   ✅ GPU NVIDIA (CUDA)
-   ✅ SQLite para persistencia
-   ✅ Flask como webhook
-   ✅ Twilio WhatsApp Sandbox
-   ✅ ngrok para exponer servidor local

Permite registrar ingresos y gastos por WhatsApp y mantener saldo
histórico persistente.

https://huggingface.co/TheBloke/Mistral-7B-Instruct-v0.2-GGUF
------------------------------------------------------------------------

# 🖥️ Requisitos de Hardware

-   GPU NVIDIA (ej: GTX 1660 Super 6GB)
-   16GB+ RAM recomendados
-   Windows x64

------------------------------------------------------------------------

# 🔧 1. Instalar Python

Descargar: https://www.python.org/downloads/

Verificar instalación:

    python --version

------------------------------------------------------------------------

# 🔧 2. Instalar dependencias Python

    pip install flask twilio requests pypandoc

------------------------------------------------------------------------

# 🔧 3. Descargar llama.cpp (CUDA)

Ir a: https://github.com/ggerganov/llama.cpp/releases

Descargar:

    Windows x64 (CUDA 12)

Extraer en:

    C:\proyectosWEB\ia\llama

Debe contener:

    llama-cli.exe
    llama-server.exe
    ggml-cuda.dll

------------------------------------------------------------------------

# 🤖 4. Descargar Modelo (Mistral 7B Instruct GGUF)

Repositorio oficial:

https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.2-GGUF

Archivo recomendado:

    mistral-7b-instruct-v0.2.Q4_K_M.gguf

Descargar con token HuggingFace:

    curl.exe -L ^
      -H "Authorization: Bearer TU_TOKEN_AQUI" ^
      -o models\mistral-7b-instruct-v0.2.Q4_K_M.gguf ^
      "https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.2-GGUF/resolve/main/mistral-7b-instruct-v0.2.Q4_K_M.gguf"

Colocar el archivo dentro de:

    llama/models/

------------------------------------------------------------------------

# 🚀 5. Ejecutar LLM con GPU

Desde carpeta llama:

    llama-server.exe ^
      -m models\mistral-7b-instruct-v0.2.Q4_K_M.gguf ^
      -c 512 ^
      -t 8 ^
      -ngl 28 ^
      --parallel 1 ^
      --batch-size 256 ^
      --host 127.0.0.1 ^
      --port 8080

Verificar que diga:

    offloaded 33/33 layers to GPU

------------------------------------------------------------------------

# 🌐 6. Crear Servidor WhatsApp (Flask)

Ejecutar:

    python whatsapp_server.py

Debe mostrar:

    Running on http://127.0.0.1:5000

------------------------------------------------------------------------

# 🌍 7. Exponer servidor con ngrok

Descargar: https://ngrok.com/download

Ejecutar:

    ngrok http 5000

Copiar URL HTTPS generada.

------------------------------------------------------------------------

# 📲 8. Configurar Twilio Sandbox

1.  Crear cuenta en: https://www.twilio.com/

2.  Ir a: Messaging → Try WhatsApp → Sandbox

3.  En "When a message comes in" colocar:

```{=html}
<!-- -->
```
    https://TU_URL_NGROK/whatsapp

Método: POST

4.  Desde tu WhatsApp enviar:

```{=html}
<!-- -->
```
    join CODIGO_SANDBOX

------------------------------------------------------------------------

# 💾 Base de Datos

Archivo generado automáticamente:

    finance.db

Tabla:

    movements

Campos:

-   id
-   type (income / expense)
-   description
-   amount
-   created_at

------------------------------------------------------------------------

# 🧠 Arquitectura

Usuario WhatsApp ↓ Twilio ↓ ngrok ↓ Flask ↓ LLM local (Mistral 7B) ↓
SQLite ↓ Respuesta WhatsApp

------------------------------------------------------------------------

# 🔥 Próximas Mejoras

-   Multiusuario por número telefónico
-   Reporte semanal automático
-   Categorías automáticas
-   Soporte voz (Whisper)
-   Deploy en VPS
-   Dockerización

------------------------------------------------------------------------

# 🏁 Proyecto Funcional

Este proyecto ya permite:

✔ Registrar ingresos ✔ Registrar gastos ✔ Mantener saldo acumulado ✔
Persistir histórico ✔ Operar desde WhatsApp ✔ Usar LLM local sin pagar
API

------------------------------------------------------------------------

Desarrollado con LLM local + Python + WhatsApp.
