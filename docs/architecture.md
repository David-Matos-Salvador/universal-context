# Arquitectura inicial

## Objetivo

Un mismo recuerdo debe poder ser guardado por un agente autorizado y consultado por otro, sin que la memoria dependa del proveedor del modelo.

## Corte 1: prueba controlada

~~~text
Codex (Streamable HTTP + header helper) ─────┐
                                             ├─ HTTPS + bearer token ─► mcp-memory-service ─► SQLite-vec + backups
Hermes life (Streamable HTTP) ────────────────┘
~~~

- La base corre como servicio independiente de Hermes y guarda datos en un volumen persistente propio.
- La conexión usa Streamable HTTP sobre HTTPS. El endpoint no será anónimo.
- Codex lee el bearer token con un helper local desde un archivo `.env` ignorado por Git.
- El perfil Hermes `life` se conecta directamente por Streamable HTTP; su configuración y secreto quedan en el perfil privado. Solo se instaló el extra opcional MCP dentro del entorno de `life`.
- La prueba usa una frase inventada, sin datos personales ni de trabajo.
- Se verifica: guardar desde Codex → buscar desde Hermes; guardar desde Hermes → buscar desde Codex.
- Los perfiles existentes life, work y career de Hermes no se modifican.

## Corte 2: memoria local por dispositivo

El cliente del Mac usa SQLite-vec como base local y modo híbrido para enviar las escrituras al hub HTTPS. El VPS conserva la base central y permite que Hermes siga disponible aunque el Mac esté apagado. El backend 13.3.0 incluye protocolo delta-sync. La prueba aislada confirmó escritura local→hub y lectura hub→Mac mediante sync manual; además, el peer delta quedó compatible y reportó un ciclo sin error. Falta confirmar que la lectura hub→Mac ocurra de forma automática en el ciclo programado. La build antigua que ahora corre en el VPS no tiene las rutas necesarias y no debe usarse como hub híbrido.

La build local v13.3.0 incluye el event log para convergencia entre nodos. Su guía advierte límites aún por validar: los tombstones no siempre impiden que reaparezca un create posterior y el log de eventos no se compacta. La prueba de esta etapa confirmó el envío local→hub, pero no la lectura hub→Mac; no se debe activar como única copia hasta cerrar esa prueba.

## Límites de acceso

- Asignar identidad distinta a cada agente.
- Usar etiquetas/particiones para personal, proyectos y trabajo.
- El agente solo recibe la información de los espacios autorizados para esa sesión.
- No activar perfiles globales ni captura automática hasta validar que aíslan por alcance.

### Límite actual del prototipo

El hub actual usa una sola `MCP_API_KEY`; cualquier cliente que la tenga obtiene acceso de lectura, escritura y administración, según la [guía del hub autoalojado](https://github.com/doobidoo/mcp-memory-service/blob/main/docs/guides/self-hosted-sync-hub.md). `MCP_AGENT_ID`, tags y particiones ayudan a clasificar/sincronizar, pero no limitan lo que el cliente puede leer. Por eso el hub de esta etapa es solo para memoria personal (`Hermes life` y Codex personal). La IA de trabajo no debe conectarse con esta misma clave.

Para unificar trabajo y vida personal sin mezclar datos, la siguiente capa debe aplicar autorización por espacio y agente, o mantener bóvedas separadas con una promoción explícita de recuerdos permitidos. La interfaz MCP podrá seguir siendo común; la política de acceso debe verificarse en el servidor, no confiar en tags indicados por el modelo.

## Lo que queda fuera del corte 1

- Importar conversaciones antiguas de ChatGPT, Claude, Gemini o Zed.
- Capturar automáticamente todos los prompts.
- Sincronización entre varios dispositivos.
- Redis, Google Drive, cifrado adicional de cliente o una API propia.
- Cambios a la instalación o memoria nativa de Hermes.

