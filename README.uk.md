[English](README.md) | [Українська](README.uk.md) | [Español](README.es.md) | [Français](README.fr.md)

# sunshine-tools-temple

Інструменти Sunshine для сонця **Temple** (TempleOS, перетворена компакт-диском перетворення Sunshine), написані на HolyC. Ті самі назви команд, що й на кожному іншому сонці, але витримані в дусі TempleOS: кільце 0, один адресний простір, жодних демонів, один читабельний вихідний файл, який можна `#include`, жодної мережі.

Стан: **0.1.0, ранній.** `tests/lint.py` проходить на хості; набір для QEMU написано, але ще не запускали (див. Тести). Справжнього заліза немає.

```
#include "C:/Sunshine/Sunshine";
Sunshine("doctor");          // або: SunDoctor;
Sunshine("backup");          // копіювати C:/Home до C:/Sunshine/Backup/N
Sunshine("backup list");
Sunshine("backup restore 1");  // у C:/Home/Restored-1, нічого не перезаписується
Sunshine("update");          // порівняти компакт-диск Temple (T:) зі встановленим
Sunshine("update run");      // зробити копію змінених файлів, потім скопіювати
Sunshine("undo");            // виконати власний C:/Temple/Undo.HC перетворення
```
| Команда | Що перевіряє / робить |
|---|---|
| doctor | диск C доступний для запису, запис зчитується назад, образи ядра й компілятора присутні, Home/Adam, запасний диск D, перетворення Temple (`C:/Temple/Done`, `Undo.HC`, усі копії, потрібні для скасування, TOOM) |
| backup, backup list, backup restore N | копія ваших файлів; відновлення ніколи не перезаписує |
| update [run] | файли на компакт-диску Temple (`Files.TXT` + `Payload/`) порівнюються зі встановленими: нові / змінені / однакові; `run` спочатку зберігає кожен замінений файл у `C:/Sunshine/Backup/N/Files` |
| undo | викликає скасування перетворення (цей файл належить конвертеру Temple) |

Не портовано (безглуздо для TempleOS): служби, репозиторії, драйвери, вибір ядра, знімки (копія Home плюс скасування перетворення — це точка відновлення), візуальне оформлення. Див. `docs/tools-matrix.md` у репозиторії SunshineOS.

## Встановлення
Додайте `Sunshine.HC` до маніфесту перетворення Temple (`components.json`: `{"name": "sunshine-tools", "source": "<this repo>", "from": "HolyC", "to": "/Sunshine"}`), щоб конвертер його встановлював, а скасування видаляло. Вручну на запущеній TempleOS: скопіюйте `Sunshine.HC` до `C:/Sunshine/` з будь-якого компакт-диска чи диска, потім `#include "C:/Sunshine/Sunshine";`.

## Тести
- `tests/lint.py [--verify-api TEMPLEOS_OR_TINKEROS_SOURCES]`: баланс синтаксису, кожна викликана функція визначена тут або є функцією TempleOS, переліченою в `tests/known_api.txt` і знайденою у вихідному коді.
- `tests/SunTest.HC` запускається всередині TempleOS; `tests/qemu_e2e.py` завантажує копію встановленої TempleOS у QEMU з тестовим компакт-диском, запускає його і зберігає знімки екрана (використовуйте під спільним `vm.lock`; потрібні `vm.py` і `redsea.py` сонця Temple).
## Ліцензія
Код: GPL-3.0-or-later для проєкту Sunshine; `Sunshine.HC` додатково пропонується як суспільне надбання, як і TempleOS.
