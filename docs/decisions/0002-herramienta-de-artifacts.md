# 0002. Herramienta para artifacts compartidos

- **Estado:** Propuesto. No hay nada desplegado
- **Fecha:** 2026-12-24
- **Issue:** [#1](https://github.com/David-Matos-Salvador/universal-context/issues/1)

## Contexto

Una IA debe poder publicar una página y devolver un enlace en un dominio propio. Otra IA debe poder leerla y publicar una versión nueva. Hace falta historial con autor, privacidad por defecto, borrado y permisos por cliente. Los artifacts son código sin revisar, así que se sirven aislados.

Se busca una herramienta existente, no programar una propia.

## Decisión

Proponer [String Artifacts](https://github.com/usestring/string-artifacts), licencia Apache-2.0, fijada en el commit `f68144ecf98ba64fcde557cdcf4a0ee775ae5bfd`. No estaba en la lista del issue; apareció al buscar alternativas.

Motivos:

- Cada IA que se conecta recibe identidad propia, con permisos por carpeta, lista de herramientas permitidas, caducidad y revocación.
- Cada versión guarda qué cliente la publicó. Ese dato lo registra el servidor. El agente y el modelo también se guardan, pero los declara la IA y podrían ser falsos.
- Trae inicio de sesión con contraseña y su propio OAuth. No requiere contratar un proveedor de identidad.
- Es un contenedor con SQLite y archivos en disco. En reposo usó unos 24 MB de memoria.

**Riesgo principal:** es un proyecto muy nuevo. Se creó el 2026-12-03, casi todo el código es de una persona, no tiene versiones publicadas y su imagen Docker no se puede descargar. Hay que construirla desde el código. Se acepta solo con commit fijo, respaldos y contenido personal no sensible al principio.

**Plan B:** [Vitrine](https://github.com/qjoly/vitrine) v0.2.3, también probada. Tiene imagen publicada e imita algunas funciones propias de los artifacts de Claude, pero no separa permisos entre las IA de una misma cuenta.

## Candidatos

Datos de GitHub al 2026-12-24. «Leído» significa documentación y partes relevantes del código, no una auditoría completa.

| Herramienta | Licencia y actividad | Autor por versión | Resultado |
|---|---|---|---|
| String Artifacts | Apache-2.0; 15 estrellas; sin versiones publicadas | Cliente, más agente y modelo declarados | **Propuesta**; probada |
| Vitrine | Apache-2.0; 11 estrellas; v0.2.3 | Nombre que declara el cliente | Plan B; probada |
| [plannotator/artifact-server](https://github.com/plannotator/artifact-server) | MIT o Apache-2.0; 461 estrellas; v0.2.0 | No verificado | Descartada; leída |
| [Stela](https://github.com/kdowding/Stela) | MIT; 1 estrella; sin cambios desde el 2026-07-19 | Usuario, no se encontró la IA | Descartada; leída |
| [Artifacts (kuyazee)](https://github.com/anvilnine/artifacts) | MIT; 16 estrellas; activa | No se encontró | Descartada; leída |
| [lexmount/artifact-site](https://github.com/lexmount/artifact-site) | Apache-2.0 o MIT; 51 estrellas; v0.6.2 | Usuario, no se encontró la IA | Descartada; leída |
| [Pinwall](https://github.com/dungnguyenv/pinwall) | Apache-2.0; 15 estrellas; activa | Usuario, no se encontró la IA | No elegida; leída en parte |

Por qué se descartan los cuatro del issue:

- **artifact-server:** es el más maduro, pero su MCP no acepta el contenido directamente. La IA tiene que subir los archivos por HTTP aparte, algo que un chat web sin terminal normalmente no puede hacer. En servidor también exige un proveedor de identidad externo y un dominio comodín.
- **Stela:** sin actividad desde julio y sin cuentas propias. Depende de un proxy de identidad delante.
- **Artifacts (kuyazee):** no se encontró OAuth, solo claves. Conserva hasta 10 versiones por archivo.
- **artifact-site:** su OAuth exige un proveedor de identidad externo, y necesita Postgres.

También se vieron ArtifactKit y Dropshelf, solo por su descripción. Se dejaron fuera por ser, respectivamente, una base para construir encima y una plataforma pensada para empresas con proveedor de identidad.

## Qué se probó

En una Mac con Docker ARM, solo en `localhost`, con datos sintéticos. Los clientes fueron programas de prueba hechos con el SDK oficial de MCP, cada uno con su propio registro OAuth y PKCE. **No se conectaron Claude, ChatGPT ni Gemini reales.**

| Prueba | String Artifacts | Vitrine |
|---|---|---|
| Publicar y abrir por enlace | Sí | Publicar sí; el contenido se abrió con un enlace temporal |
| Privado por defecto | Sí | Sí |
| Segundo cliente lee y publica v2 en el mismo enlace | Sí | Sí |
| Rechaza pisar una versión más nueva | Sí | Sí |
| Historial con el cliente de cada versión | Sí | Sí |
| Restaurar una versión anterior | Sí | Sí |
| Borrar: el enlace deja de abrir | Sí | Sí |
| Cliente sin permiso no puede leer | Sí | No hay permisos por cliente |
| Impedir que una IA borre o haga público lo de otra | Sí | No |

Solo en String Artifacts:

- Un cliente de solo lectura no pudo publicar.
- Al revocar un cliente, su acceso se cortó de inmediato y el otro siguió funcionando.
- El borrado definitivo quitó los archivos del disco en alrededor de un minuto.
- Una copia del volumen, hecha con el servicio detenido, se restauró en otro volumen: base íntegra y artifact accesible.
- En un navegador real, el código de un artifact no pudo leer cookies, llamar a la aplicación ni conectarse a otro sitio con `fetch`.

## Qué no se probó

- HTTPS, Traefik, el VPS y la imagen para `linux/amd64`.
- Las aplicaciones reales de Claude, ChatGPT y Gemini.
- Actualizar de una versión a otra, carga, ni una auditoría de seguridad completa.
- Artifacts reales de Claude. Los componentes React comunes están contemplados en la documentación, pero no se encontró soporte para `window.claude`. Los que usen esas funciones necesitarán cambios.

## Cómo se conecta cada IA

Según documentación oficial consultada el 2026-12-24. Puede cambiar.

| IA | Plan o requisito | Situación |
|---|---|---|
| Claude (web, escritorio y móvil) | Free, Pro, Max, Ultra, Team y Enterprise. Free permite un solo conector propio | Confirmado. El servidor debe ser público, en el puerto 443 |
| ChatGPT web | La ayuda oficial solo nombra Business y Enterprise/Edu. Solo web | **Plus y Pro sin confirmar:** la ayuda no los menciona, y las guías técnicas no indican plan |
| Codex (de OpenAI) | Incluido en los planes de ChatGPT, también Free y Go | Admite MCP remoto con clave u OAuth. Es la vía más segura si el plan no es Business |
| Gemini (aplicación) | Mayor de 18 años, **en EE. UU.**, en inglés, cuenta personal e historial activado. Se agrega desde la web | Confirmado con esos límites. La página no indica si pide plan de pago |
| Antigravity CLI (de Google) | Reemplazó a Gemini CLI en cuentas gratuitas, Pro y Ultra el 2026-06-18 | Admite MCP remoto con OAuth. No se confirmaron límites por plan |

ChatGPT y Gemini piden confirmación antes de escribir.

## Riesgos y límites

- Quien tenga la dirección completa del contenido puede leer esa versión hasta 24 horas, aunque sea privada. Se debe compartir el enlace normal, no ese.
- Un artifact puede cargar imágenes de cualquier sitio HTTPS y abrir ventanas nuevas. Por esa vía podría sacar los datos que contenga. No guardar secretos en artifacts.
- Un artifact puede contener instrucciones maliciosas para la IA que lo lea. La herramienta marca el contenido como no confiable, pero eso no lo impide.
- El servidor puede descargar páginas externas para importarlas. Debe estar en una red sin acceso a la memoria ni a otras aplicaciones.
- La documentación recomienda servir el contenido desde otro dominio. Un subdominio funciona, con un aislamiento más débil.

## Despliegue propuesto

Nada de esto está hecho. Cada paso en producción requiere que David lo pida.

1. Crear dos nombres DNS: `artifacts.davidmatos.lat` para la aplicación y `artifacts-content.davidmatos.lat` para el contenido. Pasar el contenido a otro dominio si se abren artifacts al público.
2. Construir la imagen `linux/amd64` desde el commit fijado, repetir las pruebas y registrar su digest.
3. Añadir un Compose propio, fuera de Coolify y separado de la memoria: datos en `/data/universal-context-artifacts`, límite de memoria, `TRUST_PROXY=true` y una red compartida solo con Traefik. No reutilizar `MCP_API_KEY`.
4. Generar la clave de firma y la contraseña de administrador en el servidor. David las guarda en Bitwarden.
5. Programar un respaldo diario de la base, los archivos y la clave de firma, y probar una restauración antes de usarlo.
6. Conectar cada IA por separado, con rol de editor en una sola carpeta. Dejar desactivados borrar, importar páginas, compartir y hacer público.
7. Verificar por HTTPS el criterio del issue: crear en una IA, editar en otra, ver versiones y borrar.

Para volver atrás: detener el contenedor y retirar los dos nombres DNS. La memoria no se toca.

Revisar esta decisión si en tres meses el proyecto sigue sin publicar versiones o queda sin mantenimiento.

## Fuentes

- [String Artifacts: agentes](https://github.com/usestring/string-artifacts/blob/f68144ecf98ba64fcde557cdcf4a0ee775ae5bfd/docs/agents.md), [seguridad](https://github.com/usestring/string-artifacts/blob/f68144ecf98ba64fcde557cdcf4a0ee775ae5bfd/docs/security-model.md) y [Docker](https://github.com/usestring/string-artifacts/blob/f68144ecf98ba64fcde557cdcf4a0ee775ae5bfd/docs/deploy/docker.md)
- [Vitrine: arquitectura](https://github.com/qjoly/vitrine/blob/main/docs/architecture.md)
- [artifact-server: MCP](https://github.com/plannotator/artifact-server/blob/main/docs/mcp.md)
- [Claude: conectores propios](https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp)
- [ChatGPT: servidores MCP propios](https://help.openai.com/en/articles/12584461-developer-mode-and-mcp-apps-in-chatgpt), [guía técnica](https://developers.openai.com/api/docs/guides/developer-mode)
- [Codex: MCP](https://learn.chatgpt.com/docs/extend/mcp) y [planes](https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan)
- [Gemini: aplicaciones propias](https://support.google.com/gemini/answer/17209137?hl=en&co=GENIE.Platform%3DDesktop)
- [Gemini CLI: aviso de reemplazo](https://github.com/google-gemini/gemini-cli) y [Antigravity: MCP](https://antigravity.google/docs/mcp)
