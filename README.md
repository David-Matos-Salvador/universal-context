# Universal Context

Memoria personal bajo control del usuario, accesible por distintas IA mediante MCP. Este repositorio contiene el diseño y la configuración de integración; **no contiene la memoria**.

## Primera etapa

Compartir una memoria en disco entre Codex y Hermes, alojada en infraestructura propia. La meta de prueba es guardar una nota sintética desde Codex y recuperarla desde Hermes, y luego invertir el flujo.

- Backend elegido para el prototipo: [mcp-memory-service](https://github.com/doobidoo/mcp-memory-service), con SQLite/SQLite-vec.
- Transporte: MCP remoto por HTTPS; no exponer HTTP sin autenticación.
- Datos: volumen persistente del servicio, separado de este repo y de los perfiles nativos de Hermes.
- Sin Redis en esta etapa: SQLite y el índice vectorial cubren el prototipo.
- Sin importar historiales todavía: primero se prueba la escritura y recuperación entre dos agentes.
- Rust queda como opción para conectores propios futuros; no conviene reimplementar el backend existente.

## Etapas

1. **Prototipo privado:** despliegue aislado, memoria de prueba y verificación bidireccional entre Codex y Hermes. Completado.
2. **Cliente local-first:** SQLite local en el Mac con envío al hub propio; luego habilitar sincronización de cambios remotos cuando la versión del hub soporte el protocolo.
3. **Conectores:** agregar otras IAs y fuentes con captura explícita, exportaciones y permisos por fuente.
4. **Portabilidad:** exportación legible, restauración, migración y borrado verificable.

## Protección de datos

Nada se carga automáticamente. Este repo solo contiene código y documentación. La memoria y los archivos de configuración locales se mantienen fuera de Git. No se comparten datos laborales entre perfiles hasta definir y probar límites de acceso.

## Estado

El servicio remoto está desplegado en `https://memory.davidmatos.lat/mcp`, protegido por bearer auth y con TLS válido. Codex y Hermes `life` completaron cada uno una operación MCP de guardar → buscar → borrar un marcador sintético. La imagen activa del VPS quedó fijada por error a una build antigua de `main`; no ofrece `/api/health/model` ni `/api/sync/capabilities`, necesarios para el modo local-first. En una prueba aislada con 13.3.0, se confirmaron escritura local→hub y lectura hub→local usando el sync manual; el ciclo delta reportó un peer compatible. El despliegue correcto está preparado en `deploy/compose.yaml`, pero todavía no se aplicó al VPS.

La caché BuildKit sin uso fue eliminada tras autorización expresa. El perfil personal `life` de Hermes es el único conectado; `work` y `career` no se modificaron ni se reiniciaron contenedores de Hermes.

El repo local vive en `/Users/work/Desktop/private/universal-context` y está publicado como [repositorio privado de GitHub](https://github.com/David-Matos-Salvador/universal-context); secretos, memoria y datos personales están excluidos.

