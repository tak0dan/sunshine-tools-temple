[English](README.md) | [Українська](README.uk.md) | [Español](README.es.md) | [Français](README.fr.md)

# sunshine-tools-temple

Las herramientas de Sunshine para el Sun **Temple** (TempleOS convertido por el CD de conversión de Sunshine), escritas en HolyC. Los mismos nombres de comandos que en cualquier otro Sun, ajustados al estilo de TempleOS: anillo 0, un solo espacio de direcciones, sin demonios, un archivo fuente legible que puedes `#include`, sin red.

Estado: **0.1.0, temprano.** `tests/lint.py` pasa en el anfitrión; la suite de QEMU está escrita pero aún no se ha ejecutado (véase Pruebas). Sin hardware real.

```
#include "C:/Sunshine/Sunshine";
Sunshine("doctor");          // o: SunDoctor;
Sunshine("backup");          // copiar C:/Home a C:/Sunshine/Backup/N
Sunshine("backup list");
Sunshine("backup restore 1");  // a C:/Home/Restored-1, no se sobrescribe nada
Sunshine("update");          // comparar el CD de Temple (T:) con lo instalado
Sunshine("update run");      // respaldar los archivos cambiados y luego copiar
Sunshine("undo");            // ejecutar el propio C:/Temple/Undo.HC de la conversión
```
| Comando | Qué comprueba / hace |
|---|---|
| doctor | la unidad C admite escritura, una escritura se lee de vuelta, imágenes de kernel y compilador presentes, Home/Adam, unidad de reserva D, la conversión de Temple (`C:/Temple/Done`, `Undo.HC`, todas las copias que necesita el deshacer, TOOM) |
| backup, backup list, backup restore N | una copia de tus archivos; una restauración nunca sobrescribe |
| update [run] | los archivos del CD de Temple (`Files.TXT` + `Payload/`) se comparan con los instalados: nuevo / cambiado / igual; `run` guarda antes cada archivo reemplazado en `C:/Sunshine/Backup/N/Files` |
| undo | llama al deshacer de la conversión (el conversor de Temple es dueño de ese archivo) |

No portado (carece de sentido en TempleOS): servicios, repositorios, controladores, selección de kernel, instantáneas (una copia de Home más el deshacer de la conversión es el punto de restauración), aspecto visual. Véase `docs/tools-matrix.md` en el repositorio de SunshineOS.

## Instalación
Añade `Sunshine.HC` al manifiesto de conversión de Temple (`components.json`: `{"name": "sunshine-tools", "source": "<this repo>", "from": "HolyC", "to": "/Sunshine"}`) para que el conversor lo instale y el deshacer lo elimine. A mano en un TempleOS en ejecución: copia `Sunshine.HC` a `C:/Sunshine/` desde cualquier CD o disco y luego `#include "C:/Sunshine/Sunshine";`.

## Pruebas
- `tests/lint.py [--verify-api TEMPLEOS_OR_TINKEROS_SOURCES]`: equilibrio de sintaxis; toda función llamada está definida aquí o es una función de TempleOS listada en `tests/known_api.txt` y encontrada en las fuentes.
- `tests/SunTest.HC` se ejecuta dentro de TempleOS; `tests/qemu_e2e.py` arranca una copia de un TempleOS instalado en QEMU con un CD de prueba, lo ejecuta y guarda capturas (úsalo bajo el `vm.lock` compartido; necesita el `vm.py` y el `redsea.py` del Sun Temple).
## Licencia
Código: GPL-3.0-or-later para el proyecto Sunshine; `Sunshine.HC` se ofrece además como dominio público, como TempleOS.
