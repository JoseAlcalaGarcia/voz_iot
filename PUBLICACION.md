# Publicación GitHub Pages + Render

1. Sube toda la carpeta del proyecto a GitHub, incluyendo `.github`. No subas `.env`.
2. Render: New Web Service, conecta el repositorio, rama main, runtime Python, Root Directory vacío, instancia Free si está disponible. Build: `pip install -r backend/requirements.txt`. Start: `cd backend && uvicorn main:app --host 0.0.0.0 --port $PORT`.
3. En Environment configura VOICE_TOKEN (aleatorio, mínimo 24 caracteres), GEMINI_API_KEY, GEMINI_MODEL, GROQ_API_KEY, GROQ_MODEL, GROQ_WHISPER_MODEL (usa los modelos probados localmente), CORS_ORIGINS=https://TU_USUARIO.github.io (sin ruta ni barra final). No habilites facturación si deseas evitar cargos.
4. Copia la URL HTTPS real de Render en `frontend/js/config.js`, constante RENDER_URL. Guarda y sube el cambio. En localhost y en el dominio onrender.com se usa el mismo origen automáticamente.
5. GitHub Settings > Pages > Source > GitHub Actions. El workflow incluido publica solo frontend. Ejecuta el workflow manualmente si hace falta.
6. Abre la URL Pages, introduce el token privado, arma, graba y confirma. La primera llamada puede tardar por arranque en frío; timeout de cliente 120 s. No se reintenta automáticamente.
7. Prueba también Swagger en la URL de Render + /docs. El token compartido es solo para demostración privada; no lo publiques. CORS no sustituye autenticación. Para uso público se necesita autenticación individual y límites persistentes. El límite actual es por proceso.

## Local
Desde backend: `python -m uvicorn main:app --host 127.0.0.1 --port 8001`. Conserva tu .env local. Consulta README.md para audio y proveedores.

## Integración futura
`command-controller.js` delega activate/stop a `vehicle-adapter.js`; `ws-client.js` emite eventos simulados. No hay conexiones AWS ni escrituras remotas. Para integrar CONTROL, reemplazar el adaptador por uno asíncrono que consulte catálogo activo y resuelva codigo a id_comando, verifique autorización de administrador en servidor, use POST estado según contrato vigente y gestione STOP, aceptación HTTP, eventos WSS y fallos. Adaptar el controlador para esperar confirmaciones asíncronas y tratar estados inciertos; no basta con cambiar una URL. Compartir un único controlador con cámara, sensores y joystick. No habilitar hardware antes de verificar estos contratos y seguridad. La IA nunca elige rutas ni ejecuta comandos.
