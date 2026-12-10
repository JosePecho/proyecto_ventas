import http from 'k6/http';
import { check } from 'k6';
import { Trend } from 'k6/metrics';

const pedidoPropioDuration = new Trend('pedido_propio_duration', true);
const pedidoAjenoDuration = new Trend('pedido_ajeno_duration', true);
const pedidoPropioPrimeraDuration = new Trend('pedido_propio_primera_duration', true);
const pedidoAjenoPrimeraDuration = new Trend('pedido_ajeno_primera_duration', true);

export const options = {
  scenarios: { clientes: { executor: 'per-vu-iterations', vus: 2, iterations: 20, maxDuration: '45s' } },
  thresholds: {
    checks: ['rate==1'],
    http_req_failed: ['rate==0'],
    http_req_duration: ['p(95)<500'],
    pedido_propio_duration: ['p(95)<500'],
    pedido_ajeno_duration: ['p(95)<500'],
  },
};

const clientes = JSON.parse(__ENV.QA_PEDIDOS_CLIENTES);
const expected = http.expectedStatuses(200, 404);

export default function () {
  const propio = clientes[__VU - 1];
  const otro = clientes[__VU % 2];
  const params = { headers: { Cookie: propio.cookie }, redirects: 0, responseCallback: expected };
  const detalle = http.get(__ENV.BASE_URL + propio.ruta, params);
  pedidoPropioDuration.add(detalle.timings.duration);
  if (__ITER === 0) pedidoPropioPrimeraDuration.add(detalle.timings.duration);
  check(detalle, {
    'cliente ve su pedido Pendiente': r => r.status === 200 && r.body.includes(propio.numero) && r.body.includes('Pendiente'),
  });
  const ajeno = http.get(__ENV.BASE_URL + otro.ruta, params);
  pedidoAjenoDuration.add(ajeno.timings.duration);
  if (__ITER === 0) pedidoAjenoPrimeraDuration.add(ajeno.timings.duration);
  check(ajeno, { 'pedido ajeno protegido': r => r.status === 404 && !r.body.includes(otro.numero) });
}
