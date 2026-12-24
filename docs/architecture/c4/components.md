**EN** | [RU](components.ru.md)

# C4 level 3 — components of the run launcher

*Planned.* The run launcher is the only container whose behaviour is already specified: the README
promises `make run`, a generated `scripts/run/index.html` and a browser that opens it, and the
[constitution](../../../specs/constitution.md) adds configuration from `.env` without defaults and
thin `Makefile` targets over a `Justfile`. The other containers get a component view when their
spec is planned.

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

The matching activity diagram: [launching a profile](../diagrams.md#activity-launching-a-profile).

| Component | Fails when | Then |
|---|---|---|
| Configuration check | `.env` is missing or a required key is empty | Stops; names the key and `.env.template` |
| Profile resolver | The requested profile does not exist | Stops; lists the profiles |
| Health wait | A service does not answer in time | Stops; names the service and the command that shows its logs |
| Run page generator | — | Lists only the services that answered |

**EN** | [RU](components.ru.md)
