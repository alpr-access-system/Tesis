# Mediciones de la API del Nodo Central

Medidas el 30 de diciembre de 2026 con el commit `542b5f3` de `alpr-admin-panel` (rama `develop`). Respaldan la sección 5.6 del informe.

| Archivo | Entorno | Qué contiene |
|---|---|---|
| `local_panel.json` | Local, base inicial | Consultas del panel |
| `desplegado_panel.json` | `https://dev-alpr.alphamusic.cl` | Las mismas consultas, a través de internet |
| `local_nodo.json` | Local, 500 vehículos ficticios | Envíos del nodo, reenvíos duplicados y ráfagas |

- **Local:** Intel Xeon E-2186M, con la API (imagen de producción) y PostgreSQL 17 en Docker, y el cliente en el mismo equipo.
- **Método:** 10 peticiones previas que no se cuentan y 100 medidas por operación; 400 en total por ráfaga.
- **Servidor desplegado:** solo se hicieron consultas de lectura. Los envíos no se midieron ahí, porque requieren la clave del nodo y dejan registros que la API no permite borrar.

Para repetirlas, ver el encabezado de `medir_api.py`. El modo `nodo` escribe datos: usar solo una base desechable.
