# Despliegue inicial en VPS

La configuración está en deploy/compose.yaml. Apunta al hub privado por HTTPS en memory.davidmatos.lat y persiste SQLite-vec y sus copias de seguridad fuera del repo, en /data/universal-context.

## Estado de despliegue (2026-12-12)

- Servicio activo en `https://memory.example.invalid/mcp`, detrás de Traefik, con certificado Let's Encrypt y bearer auth.
- Corrección pendiente: la imagen activa tiene etiqueta OCI `main`, revisión `bf23aec70ed517920b3f70e4031c82cffe9be1da` (creada el 2026-05-30) y paquete Python 10.70.3. No es el release v13.3.0 que afirmaba la versión anterior de este documento.
- La build activa devuelve 404 para `/api/health/model` y `/api/sync/capabilities`; por eso el cliente híbrido local no puede usar el hub actual.
- El manifiesto oficial de Docker Hub para v13.3.0 es `sha256:f5f3512aca326733bb62958fb7e275d44777472a0e087850b73c1631705fa56f`; el digest linux/amd64 fijado en `deploy/compose.yaml` es `sha256:714fb3f3c0aee39ff535cd4618705ee87a3da97b9f6e24c8cbde66b3c3dbd8df`.
- SQLite-vec y backups persisten en `/data/universal-context` en el VPS. La configuración para aplicar el release correcto está preparada, pero el contenedor productivo no se ha actualizado. La guía `infra-vps` pide confirmación específica antes de actualizar/reiniciar un servicio de producción.
- La caché BuildKit sin uso se limpió con autorización del usuario. No se limpiaron imágenes, volúmenes, contenedores ni logs.
- Pruebas MCP autenticadas de inicialización, `memory_health`, guardar, búsqueda exacta y borrado pasaron. Solo se usó una nota sintética, eliminada después.
- Codex tiene registrado el endpoint remoto y obtiene el bearer token mediante `deploy/codex_header_helper.py`; el secreto permanece en el archivo local ignorado `deploy/.env`.
- Hermes `life` usa Streamable HTTP directo. Se instaló el extra MCP dentro del entorno virtual de ese perfil y `hermes mcp test` conecta y descubre 18 herramientas. No se reinició Hermes; `work` y `career` siguen desconectados.
- El 2026-12-12 se completó desde Codex y desde una sesión no interactiva de Hermes `life` un ciclo MCP de guardar → búsqueda exacta → borrar sobre el mismo hub, usando marcadores sintéticos independientes.
- En la sesión Hermes, las tres llamadas MCP tuvieron éxito y el borrado quedó confirmado; el proceso alcanzó el límite de 5 iteraciones al preparar la respuesta final y devolvió código 1. El límite ocurrió después de la limpieza, no durante las operaciones MCP.

## Clientes previstos

- Codex: URL HTTPS del endpoint MCP y helper local que lee el bearer token desde el `.env` privado.
- Hermes `life`: Streamable HTTP directo al mismo endpoint. Los perfiles `work` y `career` no se conectan en esta etapa.
- Codex local-first: `deploy/compose.local.yaml` monta una base local y envía escrituras al hub. Requiere primero corregir la versión del hub. En el release 13.3.0, la prueba aislada confirmó en ambas direcciones: escritura local visible en el hub y escritura del hub visible en el cliente, ambas después de `POST /api/sync/force`. La sincronización automática programada aún no está verificada.
- La configuración global actual de Codex sigue usando el endpoint remoto; no se ha cambiado a localhost mientras el cliente híbrido aún no esté listo para uso continuo.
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
- En el stack aislado local 13.3.0, el cliente híbrido verificó el modelo y las capacidades del hub de prueba. Una nota local llegó al hub y otra nota escrita en el hub apareció en el cliente, ambas tras sync manual. El estado delta reportó peer `compatible` y un ciclo sin error; falta confirmar lectura automática en el ciclo programado.

