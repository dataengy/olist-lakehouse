[EN](submodules.md) | **RU**

# Runbook: сабмодули и локальные клоны

Четыре сетапа — git-сабмодули в `setups/` ([ADR-0001](../adr/ADR-0001-parent-repo-and-setup-submodules.ru.md)).
Родитель хранит по одному коммиту каждого сетапа: пин.

Проверено 2026-12-25 на git 2.50 в тестовом репозитории: подмена URL сабмодуля, требование
`protocol.file.allow` и `git submodule sync`. Шаги с push и pull request *не проверены*:
родительский репозиторий ещё не отправлен на GitHub.

## Клонирование

```bash
git clone --recurse-submodules https://github.com/dataengy/olist-lakehouse.git
# в клоне, сделанном без флага
git submodule update --init
```

## Посмотреть состояние

```bash
git submodule status
```

| Первый символ | Значение |
|---|---|
| пробел | Сетап стоит на закреплённом коммите |
| `+` | Сетап стоит на другом коммите, не на пине |
| `-` | Сетап не инициализирован |

## Изменить сетап и обновить его пин

Порядок важен: коммит сетапа отправляется раньше, чем родитель на него сошлётся. Схема:
[обновление пина сабмодуля](../architecture/diagrams.ru.md#активность-обновление-пина-сабмодуля).

```bash
cd setups/gcp
git switch -c feat/topic            # сабмодуль стоит в detached HEAD: сначала ветка
# правки, коммит
git push -u origin feat/topic       # затем pull request в репозитории сетапа

# после слияния в main сетапа
git fetch origin
git switch --detach origin/main
cd ../..
git switch -c chore/bump-gcp
git add setups/gcp
git commit -m "chore(setups): bump gcp"
# затем pull request в родителе
```

## Работа с локальными клонами

В `.gitmodules` комментариями записан локальный соседний клон каждого сетапа: репозитории
сетапов, лежащие рядом с родителем. Эти строки остаются закомментированными, потому что
`.gitmodules` отслеживается и общий для всех. Машина переключается на свои локальные клоны в
собственной конфигурации git.

В свежем клоне, до первого обновления:

```bash
git submodule init
git config submodule.setups/gcp.url "$(cd ../olist-lakehouse-gcp && pwd)"
git -c protocol.file.allow=always submodule update
```

`protocol.file.allow=always` обязателен: по умолчанию git отказывается клонировать сабмодуль из локального пути.

В клоне, где сетап уже получен:

```bash
git config submodule.setups/gcp.url "$(cd ../olist-lakehouse-gcp && pwd)"
git -C setups/gcp remote set-url origin "$(cd ../olist-lakehouse-gcp && pwd)"
```

Вернуться к каноническим URL из `.gitmodules`:

```bash
git submodule sync
```

## Грабли

- **Пин на коммит, который не был отправлен.** У всех остальных `git submodule update` падает.
  Сначала отправьте ветку сетапа; проверка: `git -C setups/gcp branch -r --contains HEAD`.
- **В локальном клоне нет закреплённого коммита.** С локальными URL обновление падает, если в
  соседнем клоне нет этого коммита: `git -C ../olist-lakehouse-gcp cat-file -e <commit>`.
- **Коммит в detached HEAD.** Такой коммит легко потерять; создайте ветку до правок.
- **`git submodule sync` на машине с локальными клонами** переключает её обратно на GitHub. Для
  этого команда и существует; при необходимости задайте локальные URL заново.
- **Соседний клон — не рабочая копия сабмодуля.** `setups/gcp` и `../olist-lakehouse-gcp` — две
  рабочие копии одного репозитория; коммит из одной попадает в другую только через fetch или push.

[EN](submodules.md) | **RU**
