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

1. **Prototipo privado:** despliegue aislado, memoria de prueba y verificación bidireccional entre Codex y Hermes.
2. **Alcances y replicación:** separar personal, proyectos y trabajo; probar sincronización con bases locales y hub propio.
3. **Conectores:** agregar otras IAs y fuentes con captura explícita, exportaciones y permisos por fuente.
4. **Portabilidad:** exportación legible, restauración, migración y borrado verificable.

## Protección de datos

Nada se carga automáticamente. Este repo solo contiene código y documentación. La memoria y los archivos de configuración locales se mantienen fuera de Git. No se comparten datos laborales entre perfiles hasta definir y probar límites de acceso.

## Estado

El servicio remoto está desplegado en `https://memory.davidmatos.lat/mcp`, protegido por bearer auth y con TLS válido. El ciclo MCP sintético guardar → buscar → borrar pasó y el dato de prueba se eliminó. Codex está configurado para conectar con el helper local de cabecera; Hermes `life` conecta directamente por Streamable HTTP y descubre 18 herramientas. La conexión y el descubrimiento se verificaron en ambos clientes; aún falta completar una llamada de herramienta originada dentro de Codex y demostrar el intercambio bidireccional desde ambos agentes.

La caché BuildKit sin uso fue eliminada tras autorización expresa. El perfil personal `life` de Hermes es el único conectado; `work` y `career` no se modificaron ni se reiniciaron contenedores de Hermes.

El repo local vive en `/Users/work/Desktop/private/universal-context`. Después de revisar los archivos incluidos, se publicará como repositorio privado de GitHub; secretos, memoria y datos personales están excluidos.

