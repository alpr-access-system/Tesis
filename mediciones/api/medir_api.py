"""Mide el tiempo de respuesta de la API del Nodo Central (requiere httpx).

  python medir_api.py panel URL salida.json   Solo lectura: consultas del panel y ráfaga de 20.
  python medir_api.py nodo  URL salida.json   ESCRIBE accesos y vehículos ficticios: usar solo en una
                                              base desechable. Lee la clave del nodo en EDGE_API_KEY.
URL sin /api/v1, por ejemplo http://127.0.0.1:8099
"""
import asyncio, json, math, os, random, sys, time, uuid
from datetime import datetime, timedelta, timezone
import httpx

modo, base, salida = sys.argv[1:4]
B = base.rstrip("/") + "/api/v1"
LETRAS = "BCDFGHJKLPRSTVWXYZ"
random.seed(1)
PATENTES = sorted({"".join(random.choices(LETRAS, k=4)) + f"{random.randrange(100):02d}" for _ in range(520)})[:500]
res = {}

def lote(n):
    ahora = datetime.now(timezone.utc)
    return {"eventos": [{"event_uuid": f"bench-{uuid.uuid4()}", "patente": random.choice(PATENTES),
        "sentido": random.choice(["ENTRADA", "SALIDA"]), "confianza_deteccion": 0.9, "confianza_ocr": 0.97,
        "registrado_en": (ahora - timedelta(seconds=random.randrange(40000))).isoformat()} for _ in range(n)]}

def resumen(nombre, tiempos, ok, duracion=None):
    t = sorted(x * 1000 for x in tiempos)
    p = lambda q: t[math.ceil(q * len(t)) - 1]
    r = dict(n=len(t), min=t[0], prom=sum(t) / len(t), p50=p(.5), p95=p(.95), p99=p(.99), max=t[-1], exito=100 * ok / len(t))
    if duracion: r["por_segundo"] = len(t) / duracion
    res[nombre] = {k: round(v, 1) for k, v in r.items()}
    print(f"{nombre:28}", *(f"{k}={v}" for k, v in res[nombre].items()), flush=True)

async def una(f, codigo):
    a = time.perf_counter()
    try: ok = (await f()).status_code == codigo
    except httpx.HTTPError: ok = False
    return time.perf_counter() - a, ok

async def serie(nombre, f, n=100, codigo=200):
    for _ in range(10): await f()
    r = [await una(f, codigo) for _ in range(n)]
    resumen(nombre, [x[0] for x in r], sum(x[1] for x in r))

async def rafaga(nombre, f, clientes, n=400):
    await asyncio.gather(*(una(f, 200) for _ in range(clientes)))  # abre las conexiones
    async def cliente(): return [await una(f, 200) for _ in range(n // clientes)]
    a = time.perf_counter(); r = sum(await asyncio.gather(*(cliente() for _ in range(clientes))), [])
    resumen(nombre, [x[0] for x in r], sum(x[1] for x in r), time.perf_counter() - a)

async def main():
    h = {"X-Edge-Node-Id": "PORTON-PRINCIPAL-NUNOA", "X-Edge-Api-Key": os.environ["EDGE_API_KEY"]} if modo == "nodo" else {}
    async with httpx.AsyncClient(headers=h, timeout=30, limits=httpx.Limits(max_connections=60, max_keepalive_connections=60)) as c:
        for _ in range(60):
            try:
                if (await c.get(B + "/accesos/kpis")).status_code == 200: break
            except httpx.HTTPError: pass
            await asyncio.sleep(.5)
        if modo == "panel":
            for n, r in (("indicadores", "/accesos/kpis"), ("historial", "/accesos"), ("funcionarios", "/funcionarios")):
                await serie(n, lambda: c.get(B + r))
            await rafaga("rafaga 20 indicadores", lambda: c.get(B + "/accesos/kpis"), 20)
        else:
            sem = asyncio.Semaphore(10)
            async def alta(i, p):
                async with sem:
                    return (await c.post(B + "/funcionarios", json={"rut": f"{10000000+i}-0", "nombre": f"Prueba {i}",
                        "vehiculo": {"patente": p, "marca": "Marca", "modelo": "Modelo"}})).status_code
            print("altas", (await asyncio.gather(*(alta(i, p) for i, p in enumerate(PATENTES)))).count(201))
            et = (await c.get(B + "/edge/whitelist")).headers["etag"]
            envio = lambda n: (lambda: c.post(B + "/edge/logs/batch", json=lote(n)))
            await serie("lista completa (200)", lambda: c.get(B + "/edge/whitelist"))
            await serie("lista sin cambios (304)", lambda: c.get(B + "/edge/whitelist", headers={"If-None-Match": et}), codigo=304)
            await serie("heartbeat", lambda: c.post(B + "/edge/heartbeat", json={"cola_pendiente": 0}))
            for n in (1, 50, 200, 500): await serie(f"envio {n}", envio(n))
            fijo = lote(50); await c.post(B + "/edge/logs/batch", json=fijo)
            antes = (await c.get(B + "/accesos")).json()["meta"]["total_records"]
            await serie("reenvio duplicado 50", lambda: c.post(B + "/edge/logs/batch", json=fijo))
            res["registros_creados_por_reenvios"] = (await c.get(B + "/accesos")).json()["meta"]["total_records"] - antes
            for k in (20, 50): await rafaga(f"rafaga {k} envios", envio(1), k)
            for n, r in (("indicadores", "/accesos/kpis"), ("historial", "/accesos"), ("funcionarios", "/funcionarios")):
                await serie("con carga: " + n, lambda: c.get(B + r))
            res["registros_finales"] = (await c.get(B + "/accesos")).json()["meta"]["total_records"]
            print({k: v for k, v in res.items() if k.startswith("registros")})
    json.dump({"fecha": datetime.now().isoformat(timespec="seconds"), "url": base, "modo": modo, "resultados": res},
              open(salida, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
asyncio.run(main())
