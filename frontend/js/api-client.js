import {config} from './config.js';
export async function request(url,options={}){const r=await fetch(url,{...options,signal:options.signal?AbortSignal.any([options.signal,AbortSignal.timeout(45000)]):AbortSignal.timeout(10000)});if(!r.ok)throw Error(`HTTP ${r.status}`);return r.json()}
export const catalog=()=>request(`${config.base}/api/vehiculos/${config.vehicle}/comandos`);
