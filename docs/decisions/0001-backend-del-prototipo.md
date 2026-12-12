# 0001. Backend de memoria para el prototipo

- **Estado:** Propuesto para la etapa 1
- **Fecha:** 2026-12-12

## Contexto

El objetivo inmediato es compartir contexto entre Codex y Hermes remoto. Debe guardarse en almacenamiento propio y fuera del repo de código. Hermes ya tiene perfiles y memoria separados; no se deben alterar durante la primera prueba.

## Decisión

Probar doobidoo/mcp-memory-service como backend. Ofrece MCP remoto, almacenamiento SQLite/SQLite-vec, integración documentada con Codex y una opción de hub autoalojado para sincronizar dispositivos. Licencia Apache-2.0; al 2026-12-12, el repositorio muestra 2.2k estrellas, más de 4,000 commits y la versión v13.3.0.

Para la primera prueba, un servicio SQLite-vec separado guarda una sola nota sintética. Redis queda fuera porque no hace falta para demostrar el flujo. No se implementa una memoria propia en Rust mientras el backend cubra el requisito.

## Consecuencias

- La aplicación y los datos viven fuera de este repo.
- La conexión remota requiere HTTPS y autenticación.
- La integración se prueba antes de activar captura o búsqueda automática en sesiones reales.
- Después se decide si usar hub + SQLite local por dispositivo.

## Fuentes

- https://github.com/doobidoo/mcp-memory-service
- https://github.com/doobidoo/mcp-memory-service/blob/main/docs/remote-mcp-setup.md
- https://github.com/doobidoo/mcp-memory-service/blob/main/docs/guides/self-hosted-sync-hub.md

