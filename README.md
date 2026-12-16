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
2. **Cliente local-first:** SQLite local en el Mac con sincronización bidireccional al hub propio. Las dos direcciones se verificaron manualmente; el ciclo programado queda pendiente de una comprobación sin intervención.
3. **Conectores:** agregar otras IAs y fuentes con captura explícita, exportaciones y permisos por fuente.
4. **Portabilidad:** exportación legible, restauración, migración y borrado verificable.

## Protección de datos

Nada se carga automáticamente. Este repo solo contiene código y documentación. La memoria y los archivos de configuración locales se mantienen fuera de Git. No se comparten datos laborales entre perfiles hasta definir y probar límites de acceso.

## Estado

El hub `v0.1.0` está desplegado en `https://memory.davidmatos.lat/mcp`, protegido por bearer auth y TLS. Corre la imagen oficial v13.3.0 por digest. La base SQLite del VPS se conservó y se creó una copia consistente cuya integridad se verificó. Codex usa un cliente híbrido local en `127.0.0.1:18766`; el hub reporta el peer `hub` como compatible. Una prueba MCP sintética comprobó sincronización local→hub y hub→local. Los marcadores de prueba se borraron y las búsquedas finales quedaron vacías.

Hermes `life` continúa conectado directamente al hub y `hermes mcp test universal-context` descubrió 27 herramientas. No reinicié Hermes ni conecté los perfiles `work` o `career`. El conector MCP de Codex quedó apuntando al cliente local y se verificó un store → búsqueda exacta → borrado usando solo un marcador sintético.

La clave única del hub da acceso de lectura, escritura y administración. Por eso la memoria laboral todavía no se conecta al mismo hub; falta definir permisos por servidor o bóvedas separadas.

La caché BuildKit sin uso se eliminó con autorización expresa. No se tocaron imágenes, volúmenes, contenedores ni logs para esa limpieza.

El repo local vive en `/Users/work/Desktop/private/universal-context` y está publicado como [repositorio privado de GitHub](https://github.com/David-Matos-Salvador/universal-context); secretos, memoria y datos personales están excluidos.

