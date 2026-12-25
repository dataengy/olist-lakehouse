[EN](components.md) | **RU**

# C4, уровень 3 — компоненты запуска профиля

*План.* Запуск профиля (run launcher) — единственный контейнер, поведение которого уже описано:
README обещает `make run`, сгенерированный `scripts/run/index.html` и браузер, который его
открывает, а [конституция](../../../specs/constitution.ru.md) добавляет конфигурацию из `.env` без
значений по умолчанию и тонкие цели `Makefile` поверх `Justfile`. Остальные контейнеры получат
представление компонентов, когда будет планироваться их спецификация.
Подписи внутри схемы оставлены английскими: это имена компонентов и команд.

```mermaid
C4Component
    title Run launcher — components (planned)
    Person(eng, "Engineer")
    Container_Ext(compose, "Compose runtime", "Docker Compose", "Starts the services of the selected profiles")
    Container_Ext(browser, "Browser", "any", "Shows the run page")
    Container_Boundary(run, "Run launcher") {
        Component(mk, "make run", "Makefile", "Thin user entry point")
        Component(env, "Configuration check", "Justfile recipe", "Reads .env; stops and names the missing keys")
        Component(prof, "Profile resolver", "Justfile recipe", "Maps the requested profile to Compose profiles")
        Component(health, "Health wait", "Justfile recipe", "Waits until the services of the profile answer")
        Component(idx, "Run page generator", "script", "Writes scripts/run/index.html with instructions and service URLs")
    }
    Rel(eng, mk, "Runs")
    Rel(mk, env, "Calls")
    Rel(env, prof, "Passes validated settings")
    Rel(prof, compose, "Starts the selected profiles")
    Rel(prof, health, "Calls")
    Rel(health, compose, "Polls service state")
    Rel(health, idx, "Passes the reachable services")
    Rel(idx, browser, "Opens the run page")
```

Соответствующая диаграмма активности: [запуск профиля](../diagrams.ru.md#активность-запуск-профиля).

| Компонент | Когда отказывает | Что происходит |
|---|---|---|
| Configuration check | Нет `.env` или пуст обязательный ключ | Останов; называет ключ и `.env.template` |
| Profile resolver | Запрошенного профиля не существует | Останов; перечисляет профили |
| Health wait | Сервис не ответил вовремя | Останов; называет сервис и команду, показывающую его логи |
| Run page generator | — | Перечисляет только ответившие сервисы |

[EN](components.md) | **RU**
