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

1. **Prototipo privado:** despliegue aislado, memoria de prueba, conexión Codex ↔ servicio ↔ Hermes y verificación bidireccional.
2. **Alcances y replicación:** separar personal, proyectos y trabajo; probar sincronización con bases locales y hub propio.
3. **Conectores:** agregar otras IAs y fuentes con captura explícita, exportaciones y permisos por fuente.
4. **Portabilidad:** exportación legible, restauración, migración y borrado verificable.

## Protección de datos

Nada se carga automáticamente. Este repo solo contiene código y documentación. La memoria y los archivos de configuración locales se mantienen fuera de Git. No se comparten datos laborales entre perfiles hasta definir y probar límites de acceso.

## Estado

El directorio local y el plan están preparados. La publicación en GitHub depende de que la conexión de GitHub esté disponible en Codex; gh auth status informó que la sesión local actual no es válida.

