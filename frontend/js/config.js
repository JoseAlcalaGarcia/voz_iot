// Solo el servicio auxiliar puede usar Internet. El vehículo sigue simulado.
const local = ['localhost','127.0.0.1','[::1]'].includes(location.hostname);
// Sustituir por la URL HTTPS asignada por Render, sin barra final.
export const RENDER_URL = 'https://voz-iot-api.onrender.com';
const base = local || location.hostname.endsWith('.onrender.com') ? location.origin : RENDER_URL;
export const config = Object.freeze({mode:'simulation',vehicle:1,voice:base ? new URL('/voice/interpret',base).href : null, voiceOrigin:base ? new URL(base).origin : null});
