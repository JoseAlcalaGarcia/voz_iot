// Puerto de ejecución: un futuro adaptador REST implementará activate/stop.
// Los códigos son códigos de catálogo, NO identificadores de filas remotas.
import {emitLocal} from './ws-client.js';
export const vehicleAdapter=Object.freeze({
 activate(code){emitLocal(code)},
 stop(){emitLocal(null)}
});
