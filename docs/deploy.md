# Despliegue inicial en VPS

La configuración está en deploy/compose.yaml. Apunta al hub privado por HTTPS en memory.davidmatos.lat y persiste SQLite-vec y sus copias de seguridad fuera del repo, en /data/universal-context.

## Estado de despliegue (2026-12-12)

- Servicio activo en `https://memory.example.invalid/mcp`, detrás de Traefik, con certificado Let's Encrypt y bearer auth.
- La imagen `mcp-memory-service` v13.3.0 está fijada por digest; SQLite-vec y backups persisten en `/data/universal-context` en el VPS.
- La caché BuildKit sin uso se limpió con autorización del usuario. No se limpiaron imágenes, volúmenes, contenedores ni logs.
- Pruebas MCP autenticadas de inicialización, `memory_health`, guardar, búsqueda exacta y borrado pasaron. Solo se usó una nota sintética, eliminada después.
- Codex tiene registrado el endpoint remoto y obtiene el bearer token mediante `deploy/codex_header_helper.py`; el secreto permanece en el archivo local ignorado `deploy/.env`.
- Hermes `life` usa Streamable HTTP directo. Se instaló el extra MCP dentro del entorno virtual de ese perfil y `hermes mcp test` conecta y descubre 18 herramientas. No se reinició Hermes; `work` y `career` siguen desconectados.
- La conexión y descubrimiento están verificados en ambos clientes. Falta verificar el ciclo completo con llamadas originadas dentro de Codex y Hermes.

## Clientes previstos

- Codex: URL HTTPS del endpoint MCP y helper local que lee el bearer token desde el `.env` privado.
- Hermes `life`: Streamable HTTP directo al mismo endpoint. Los perfiles `work` y `career` no se conectan en esta etapa.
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
- Hermes `life` reporta conexión y 18 herramientas. Aún no hay una llamada de memoria completada desde una sesión/agente de Hermes o Codex.

