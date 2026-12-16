# Arquitectura inicial

## Objetivo

Un mismo recuerdo debe poder ser guardado por un agente autorizado y consultado por otro, sin que la memoria dependa del proveedor del modelo.

## Corte 1: hub compartido

~~~text
Codex y ChatGPT ─► MCP local + SQLite-vec ── delta sync ──► hub VPS + SQLite-vec
Hermes life ──────────────────────────────── HTTPS/MCP ───► hub VPS
~~~

- La base corre como servicio independiente de Hermes y guarda datos en un volumen persistente propio.
- La conexión usa Streamable HTTP sobre HTTPS. El endpoint no será anónimo.
- Codex usa el endpoint local `http://127.0.0.1:18766/mcp`; el helper lee la clave del cliente desde `deploy/.env.local`, ignorado por Git.
- El perfil Hermes `life` se conecta directamente por Streamable HTTP; su configuración y secreto quedan en el perfil privado. Solo se instaló el extra opcional MCP dentro del entorno de `life`.
- Hermes `life` pasó la prueba MCP y descubrió 27 herramientas.
- Se usaron solo marcadores sintéticos. La sincronización manual se verificó en ambas direcciones y todos los marcadores se borraron.
- Los perfiles existentes life, work y career de Hermes no se modifican.

## Corte 2: memoria local por dispositivo

El cliente del Mac usa SQLite-vec como base local y modo híbrido para sincronizar con el hub HTTPS. El VPS conserva la base central y permite que Hermes siga disponible aunque el Mac esté apagado. El backend 13.3.0 negocia delta-sync; el peer `hub` reporta `compatible` y ciclo `synced`. Las dos direcciones se verificaron manualmente. El ciclo automático está configurado cada 90 segundos, pero falta una comprobación desatendida para certificarlo.

La imagen v13.3.0 del hub está desplegada y el cliente local está activo. La guía del backend advierte límites pendientes en tombstones y compactación del log de eventos; no se debe tratar la sincronización como sustituto de respaldos.

## Límites de acceso

- Asignar identidad distinta a cada agente.
- Usar etiquetas/particiones para personal, proyectos y trabajo.
- El agente solo recibe la información de los espacios autorizados para esa sesión.
- No activar perfiles globales ni captura automática hasta validar que aíslan por alcance.

### Límite actual del prototipo

El hub actual usa una sola `MCP_API_KEY`; cualquier cliente que la tenga obtiene acceso de lectura, escritura y administración, según la [guía del hub autoalojado](https://github.com/doobidoo/mcp-memory-service/blob/main/docs/guides/self-hosted-sync-hub.md). `MCP_AGENT_ID`, tags y particiones ayudan a clasificar/sincronizar, pero no limitan lo que el cliente puede leer. Por eso el hub de esta etapa es solo para memoria personal (`Hermes life` y Codex personal). La IA de trabajo no debe conectarse con esta misma clave.

Para unificar trabajo y vida personal sin mezclar datos, la siguiente capa debe aplicar autorización por espacio y agente, o mantener bóvedas separadas con una promoción explícita de recuerdos permitidos. La interfaz MCP podrá seguir siendo común; la política de acceso debe verificarse en el servidor, no confiar en tags indicados por el modelo.

## Lo que queda fuera de esta etapa

- Importar conversaciones antiguas de ChatGPT, Claude, Gemini o Zed.
- Capturar automáticamente todos los prompts.
- Sincronización automática aún no observada durante un ciclo desatendido.
- Redis, Google Drive, cifrado adicional de cliente o una API propia.
- Cambios a la instalación o memoria nativa de Hermes.

