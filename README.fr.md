[English](README.md) | [Українська](README.uk.md) | [Español](README.es.md) | [Français](README.fr.md)

# sunshine-tools-temple

Les outils Sunshine pour le soleil **Temple** (TempleOS converti par le CD de conversion Sunshine), écrits en HolyC. Mêmes noms de commandes que sur tout autre soleil, tenus dans l'esprit de TempleOS : anneau 0, un seul espace d'adressage, pas de démons, un seul fichier source lisible que l'on peut `#include`, pas de réseau.

État : **0.1.0, précoce.** `tests/lint.py` réussit sur l'hôte ; la suite QEMU est écrite mais n'a pas encore été exécutée (voir Tests). Pas de matériel réel.

```
#include "C:/Sunshine/Sunshine";
Sunshine("doctor");          // ou : SunDoctor;
Sunshine("backup");          // copier C:/Home vers C:/Sunshine/Backup/N
Sunshine("backup list");
Sunshine("backup restore 1");  // vers C:/Home/Restored-1, rien n'est écrasé
Sunshine("update");          // comparer le CD Temple (T:) avec ce qui est installé
Sunshine("update run");      // sauvegarder les fichiers modifiés, puis copier
Sunshine("undo");            // exécuter le propre C:/Temple/Undo.HC de la conversion
```
| Commande | Ce qu'elle vérifie / fait |
|---|---|
| doctor | lecteur C accessible en écriture, une écriture se relit, images du noyau et du compilateur présentes, Home/Adam, lecteur de secours D, la conversion Temple (`C:/Temple/Done`, `Undo.HC`, toutes les sauvegardes dont l'annulation a besoin, TOOM) |
| backup, backup list, backup restore N | une copie de vos fichiers ; une restauration n'écrase jamais |
| update [run] | les fichiers du CD Temple (`Files.TXT` + `Payload/`) comparés à ceux installés : nouveau / modifié / identique ; `run` enregistre d'abord chaque fichier remplacé sous `C:/Sunshine/Backup/N/Files` |
| undo | appelle l'annulation de la conversion (le convertisseur Temple possède ce fichier) |

Non porté (sans objet sur TempleOS) : services, dépôts, pilotes, sélection du noyau, instantanés (une copie de Home plus l'annulation de la conversion forment le point de restauration), visuels. Voir `docs/tools-matrix.md` dans le dépôt SunshineOS.

## Installation
Ajoutez `Sunshine.HC` au manifeste de conversion Temple (`components.json` : `{"name": "sunshine-tools", "source": "<this repo>", "from": "HolyC", "to": "/Sunshine"}`) pour que le convertisseur l'installe et que l'annulation le supprime. À la main sur un TempleOS en marche : copiez `Sunshine.HC` dans `C:/Sunshine/` depuis n'importe quel CD ou disque, puis `#include "C:/Sunshine/Sunshine";`.

## Tests
- `tests/lint.py [--verify-api TEMPLEOS_OR_TINKEROS_SOURCES]` : équilibre syntaxique, toute fonction appelée est définie ici ou est une fonction TempleOS listée dans `tests/known_api.txt` et trouvée dans les sources.
- `tests/SunTest.HC` s'exécute dans TempleOS ; `tests/qemu_e2e.py` démarre une copie d'un TempleOS installé sous QEMU avec un CD de test, l'exécute et enregistre des captures (à utiliser sous le `vm.lock` partagé ; nécessite le `vm.py` et le `redsea.py` du soleil Temple).
## Licence
Code : GPL-3.0-or-later pour le projet Sunshine ; `Sunshine.HC` est en outre offert au domaine public, comme TempleOS.
