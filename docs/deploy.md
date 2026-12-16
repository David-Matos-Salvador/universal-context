# Despliegue inicial en VPS

La configuración está en deploy/compose.yaml. Apunta al hub privado por HTTPS en memory.davidmatos.lat y persiste SQLite-vec y sus copias de seguridad fuera del repo, en /data/universal-context.

## Estado de despliegue (2026-12-14)

- Servicio activo en `https://memory.davidmatos.lat/mcp`, detrás de Traefik, con certificado Let's Encrypt y bearer auth.
- La imagen antigua activa antes del cambio tenía etiqueta OCI `main`, revisión `bf23aec70ed517920b3f70e4031c82cffe9be1da` y paquete Python 10.70.3. El 2026-12-14 se actualizó el hub al release v13.3.0 con el tag del repo `v0.1.0`.
- El manifiesto oficial de Docker Hub para v13.3.0 es `sha256:f5f3512aca326733bb62958fb7e275d44777472a0e087850b73c1631705fa56f`; el digest linux/amd64 fijado en `deploy/compose.yaml` es `sha256:714fb3f3c0aee39ff535cd4618705ee87a3da97b9f6e24c8cbde66b3c3dbd8df`.
- El contenedor corre con el digest fijado. `/api/health/model`, `/api/sync/capabilities` y el handshake MCP responden HTTP 200; el hub anunció 27 herramientas. Se mantiene el volumen `/data/universal-context`. Antes del cambio se creó `/data/universal-context/backups/pre-v0.1.0-20261213.sqlite`; `PRAGMA integrity_check` devolvió `ok`. También se guardó una copia del Compose previo en `compose.yaml.bak-pre-v0.1.0-20261213`.
- La caché BuildKit sin uso se limpió con autorización del usuario. No se limpiaron imágenes, volúmenes, contenedores ni logs.
- Pruebas MCP autenticadas de inicialización, `memory_health`, guardar, búsqueda exacta y borrado pasaron. Solo se usó una nota sintética, eliminada después.
- Codex tiene registrado el endpoint remoto y obtiene el bearer token mediante `deploy/codex_header_helper.py`; el secreto permanece en el archivo local ignorado `deploy/.env`.
- Hermes `life` usa Streamable HTTP directo. Se instaló el extra MCP dentro del entorno virtual de ese perfil y `hermes mcp test` conecta y descubre 18 herramientas. No se reinició Hermes; `work` y `career` siguen desconectados.
- El 2026-12-12 se completó desde Codex y desde una sesión no interactiva de Hermes `life` un ciclo MCP de guardar → búsqueda exacta → borrar sobre el mismo hub, usando marcadores sintéticos independientes.
- En la sesión Hermes, las tres llamadas MCP tuvieron éxito y el borrado quedó confirmado; el proceso alcanzó el límite de 5 iteraciones al preparar la respuesta final y devolvió código 1. El límite ocurrió después de la limpieza, no durante las operaciones MCP.

## Clientes previstos

- Codex: el MCP global apunta a `http://127.0.0.1:18766/mcp`, con helper local que lee la clave del cliente desde `deploy/.env.local`. El contenedor local queda enlazado solo a loopback y conserva una base SQLite local.
- Hermes `life`: Streamable HTTP directo al mismo endpoint. Los perfiles `work` y `career` no se conectan en esta etapa.
- Codex local-first: `deploy/compose.local.yaml` ejecuta modo híbrido con SQLite-vec local y sincronización delta cada 90 segundos. El peer `hub` reporta `compatible`, versión 13.3.0 y protocolo 1. Se verificaron manualmente escritura local→hub y hub→local con `POST /api/sync/force`; además, una escritura local llegó al hub en 5 segundos sin forzar sync.
- El conector MCP de Codex está habilitado con la URL local y el helper fue probado con `.env.local`; la clave no se imprimió ni se subió a Git.
- ChatGPT web, Claude y otros: una etapa posterior, cuando se configure y verifique OAuth para clientes de navegador.

## Límites

- El volumen de datos está fuera de Git.
- No se importan historiales ni datos laborales durante la prueba.
- No se cambia la configuración ni la memoria nativa de Hermes.

## Validación local

- Imagen v13.3.0 arranca en Docker para ARM en este Mac con modo HTTP y SQLite-vec.
- `/mcp` acepta bearer auth; initialize y tools/list respondieron con 18 herramientas.
- Sin bearer auth, `/mcp` devuelve HTTP 401.
- `memory_store`, búsqueda exacta y borrado por hash funcionaron con una nota sintética, que se eliminó.
- La configuración global de Codex reporta el servidor habilitado y el helper devuelve la cabecera de autorización sin exponer el secreto.
- La prueba de Codex terminó con código 0. La prueba de Hermes reportó las operaciones y limpieza como exitosas, aunque su proceso terminó con código 1 por alcanzar el límite de iteraciones configurado.
- En el cliente híbrido del Mac, el health check y las capacidades devuelven HTTP 200. El estado delta mostró `status=synced`, peer `compatible`, cero errores y protocolo 1.
- Se verificó escritura local→hub y pull hub→local con marcadores sintéticos; ambos se borraron y las búsquedas finales en ambos lados quedaron vacías.
- Una escritura local sintética llegó al hub por el ciclo delta programado sin llamar a `force sync`; se eliminó después y la limpieza quedó confirmada en ambos lados.
- Hermes `life` pasó `hermes mcp test universal-context` y descubrió 27 herramientas. El conector MCP de Codex quedó configurado a localhost; una llamada sintética store→search→delete a través del conector del cliente también se sincronizó al hub y se limpió.
- `memory_health` del cliente local muestra `cloudflare_sync=sync_failing`, aunque `/api/sync/status` reporta el peer `hub` como compatible y los ciclos como `synced`. El flujo real se verificó por ambos endpoints; el indicador heredado de Cloudflare parece no corresponder al backend HTTP.

