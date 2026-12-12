# Despliegue inicial en VPS

La configuración está en deploy/compose.yaml. Apunta al hub privado por HTTPS en memory.davidmatos.lat y persiste SQLite-vec y sus copias de seguridad fuera del repo, en /data/universal-context.

## Estado de despliegue (2026-12-12)

- El VPS responde por SSH y conserva su red `coolify` y proxy Traefik.
- El sistema raíz tiene solo 573 MB libres (100% usado). No desplegar ni descargar imágenes hasta liberar espacio de forma revisada; no ejecutar `docker prune` a ciegas.
- `docker system df` informa 5.6 GB de caché de build reclamable; eliminar solo esa caché es el candidato de menor impacto, pero requiere aprobación porque se perdería y habría que reconstruirla. No se tocarán imágenes, volúmenes, contenedores ni logs.
- Crear deploy/.env en el servidor con una clave aleatoria; no copiarla al repo ni al chat.
- Confirmar que el servicio arranca en el puerto 8000, presenta /mcp y responde con autenticación.
- No activar escritura desde Hermes hasta probar desde Codex con una memoria sintética.

## Clientes previstos

- Codex: URL HTTPS del endpoint MCP y bearer token leído desde una variable de entorno local.
- Hermes: endpoint MCP remoto con autenticación por header.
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
- Codex CLI carga la configuración MCP aislada en `.codex-local`. La prueba de escritura desde `codex exec` pidió aprobación interactiva y fue cancelada; no se verificó aún una llamada de herramienta completada desde el cliente Codex.
- El endpoint HTTPS aún no está listo; el dominio devuelve el certificado por defecto de Traefik.

