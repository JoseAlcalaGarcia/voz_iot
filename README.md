> **Versión de publicación:** consulta [PUBLICACION.md](PUBLICACION.md) para GitHub Pages + Render. La comunicación con el vehículo permanece simulada.

**Modo local obligatorio:** no se conecta a AWS, RDS ni WSS remoto. Solo Gemini/Groq requieren Internet para interpretar audio. Bootstrap se carga desde CDN.

# Voice IoT — laboratorio independiente

## Instalación Windows / VS Code
Python 3.11+ recomendado. Desde la carpeta backend, PowerShell:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
python -c "import secrets; print(secrets.token_urlsafe(32))"
```
Copia el token generado a VOICE_TOKEN en .env. Es una credencial independiente del laboratorio, no una sesión del vehículo. No publiques el token ni las claves. Introduce el token en la interfaz; no se guarda en localStorage.

Gemini: https://aistudio.google.com/apikey — inicia sesión, crea una clave en un proyecto sin facturación y copia a GEMINI_API_KEY. Comprueba modelo y nivel gratuito en https://ai.google.dev/gemini-api/docs/pricing y https://ai.google.dev/gemini-api/docs/rate-limits. El nivel gratuito puede usar contenido para mejorar productos; no envíes datos privados.
Groq: https://console.groq.com/keys — crea una clave en una organización gratuita, copia a GROQ_API_KEY. Consulta https://console.groq.com/docs/rate-limits y https://console.groq.com/docs/speech-to-text y https://console.groq.com/docs/structured-outputs. No actives facturación. No hay garantía de cuota ilimitada ni verificación automática de plan. Modelos configurables en .env.

```powershell
python -m uvicorn main:app --host 127.0.0.1 --port 8001
```
Abre http://localhost:8001 (localhost es contexto seguro para micrófono). Swagger: http://localhost:8001/docs. Authorize: token auxiliar. POST /voice/interpret: provider gemini o groq y WAV PCM mono 16 kHz 16 bits, hasta 8 s. Puedes generar WAV desde una grabación usando ffmpeg: `ffmpeg -i grabacion.m4a -t 8 -ac 1 -ar 16000 -c:a pcm_s16le prueba.wav`. No se guarda audio por defecto. El navegador convierte MediaRecorder a WAV; compatibilidad de decodificación depende del navegador.

## Pruebas
Desde raíz: `python -m pytest -q tests` (con entorno activo). 15 pruebas de esquema ejecutadas durante creación. Pruebas manuales pendientes: cada frase del catálogo, ruido, silencio, permisos denegados, cancelar durante captura/IA, ocultar pestaña, Escape, 429, token incorrecto, audio largo, WSS caído, caducidad de propuesta. Confirmar que no hay POST al servidor del vehículo. No abrir Postman contra AWS. Los eventos se simulan en memoria.

## Contratos y alcance
Catálogo histórico: 1 AVANZAR, 2 RETROCEDER, 3 GIRO_DERECHA, 4 GIRO_IZQUIERDA, 5 ROTAR_DERECHA, 6 ROTAR_IZAUIERDA (ortografía histórica), 7 EXCAVAR, 8 SOLTAR, 9 LUZ, 10 SONIDO, 11 DEMO_DEFECTO (excluido). Frases exactas y sinónimos en schemas.py. STOP local sin código inventado. La IA no decide rutas. No hay consultas remotas al vehículo. El catálogo es histórico y local. Contrato histórico POST /api/vehiculos/1/estado: id_comando, conectado, origen; NO se implementa escritura hasta validar OpenAPI vigente, autorización, parada y aislamiento físico. No se ha comprobado el catálogo actual, diagnóstico RDS, ni autenticación real del vehículo. WSS simulado en memoria, sin socket real. No se modifica CONTROL ni RDS. El servicio auxiliar no ejecuta movimientos. Rate limit local por proceso, no distribuido. Duración simulada 250–2000 ms; propuesta 15 s. No usar como controlador físico ni sistema de parada de emergencia.

## Publicación futura
Android Chrome/iOS Safari: usar HTTPS válido, permiso explícito, mantener pestaña visible; probar MediaRecorder y decodificación en dispositivo. En IIS crear sitio auxiliar independiente con HTTPS y proxy a 127.0.0.1:8001, límite de cuerpo 2.1 MB y timeout apropiado; no tocar reglas de CONTROL. Para Pages publicar solo frontend, cambiar config.voice a URL HTTPS auxiliar y CORS_ORIGINS al origen exacto de Pages (sin ruta). No publicar .env. Antes de exposición pública reemplazar token compartido por autenticación individual verificada, aplicar rate limit distribuido y verificar límites de proxy. No se ha desplegado. Para integrar cámara, acelerómetro y voz en CONTROL, usar un único árbitro de movimientos y autorización en servidor, parada segura y watchdog físico antes de conectar hardware.
