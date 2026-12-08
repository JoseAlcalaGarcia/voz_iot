// Bus de eventos en memoria: no abre sockets ni conexiones de red.
const bus=new EventTarget();
export function observe(log,status){status('Simulado local');bus.addEventListener('estado',e=>log('Evento WSS SIMULADO: '+JSON.stringify(e.detail)));}
export function emitLocal(codigo){bus.dispatchEvent(new CustomEvent('estado',{detail:{tipo:'estado_vehiculo',accion:'actualizar',datos:{id_vehiculo:1,codigo},simulado:true}}));}
