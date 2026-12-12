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

El proyecto soporta almacenamiento local y sincronización híbrida hacia un hub MCP autoalojado. Después de probar el corte 1, se puede correr un almacén local en el Mac y mantener una réplica sincronizada en el VPS. Así los datos permanecen disponibles aunque el portátil esté apagado.

## Límites de acceso

- Asignar identidad distinta a cada agente.
- Usar etiquetas/particiones para personal, proyectos y trabajo.
- El agente solo recibe la información de los espacios autorizados para esa sesión.
- No activar perfiles globales ni captura automática hasta validar que aíslan por alcance.

## Lo que queda fuera del corte 1

- Importar conversaciones antiguas de ChatGPT, Claude, Gemini o Zed.
- Capturar automáticamente todos los prompts.
- Sincronización entre varios dispositivos.
- Redis, Google Drive, cifrado adicional de cliente o una API propia.
- Cambios a la instalación o memoria nativa de Hermes.

