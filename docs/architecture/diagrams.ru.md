[EN](diagrams.md) | **RU**

# Архитектурные схемы

Общие представления, которые помещаются внутри документа: ментальные модели, потоки данных,
активности, одна последовательность и один жизненный цикл. Большие представления C4 лежат в
[`c4/`](c4/README.ru.md); модель исходных данных с ERD — в [`data-model.ru.md`](data-model.ru.md).
Всё показанное — *план*, кроме общего ядра и пакетного пути сетапа dagster-clickhouse: они уже есть
([обзор](overview.ru.md#что-уже-есть)).
Подписи внутри схем оставлены английскими: это имена компонентов и команд.

## Ментальная модель: одно ядро — N сетапов

```mermaid
flowchart TB
    subgraph core["Shared core: olist-lakehouse-core, submodule core/"]
        ct["Data contract of the raw tables"]
        ds["CSV check against the contract"]
        dm["dbt package: core and marts"]
        sm["Metric definitions (planned)"]
    end
    core --> lc["Local core (planned)<br/>Compose profiles in the parent"]
    core --> s1["setups/dagster-clickhouse"]
    core -.-> s2["setups/yandex-cloud (planned)"]
    core -.-> s3["setups/gcp (planned)"]
    core -.-> s4["setups/databricks-fe (planned)"]
    core -.-> s5["setups/sqlmesh-kestra-starrocks (planned)"]
    core -.-> s6["setups/dbt2-gcp-duckdb (planned)"]
```

## Ментальная модель: путь данных

```mermaid
flowchart LR
    src[/"Olist dataset<br/>CSV files"/] --> ing["Ingest<br/>batch load, event replay"]
    ing --> brk[["Broker<br/>Kafka API"]]
    ing --> lh[("Lakehouse tables<br/>Iceberg")]
    brk --> lh
    lh --> tr["Transform<br/>dbt"]
    tr --> srv[("Serving<br/>ClickHouse")]
    srv --> sem["Semantic layer<br/>metrics"]
    sem --> bi["BI<br/>dashboards"]
    orc["Orchestrator"] -.-> ing
    orc -.-> tr
    ctr["Contracts and quality checks"] -.-> lh
    ctr -.-> srv
```

## Ментальная модель: профили на слабом железе

Профили — группы сервисов, которые запускаются сами по себе. Разбиение ниже — предложение, пока
не закрыт [вопрос 4](../OPEN-QUESTIONS.ru.md).

```mermaid
flowchart TB
    subgraph batch["Batch profile (first)"]
        sp["Spark with Iceberg"] --> db["dbt"] --> ch["ClickHouse"] --> mb["Metabase"]
    end
    subgraph stream["Streaming profile"]
        rp["Event replay"] --> br["Redpanda or Kafka"]
    end
    subgraph orch["Orchestration profiles (alternatives)"]
        af["Airflow with Cosmos"]
        dg["Dagster"]
    end
    subgraph semantic["Semantic profile"]
        mf["MetricFlow"]
        cu["Cube"]
    end
    br --> sp
    af -.-> sp
    dg -.-> sp
    ch --> mf
    ch --> cu
```

## Диаграмма потоков данных, уровень 0

```mermaid
flowchart LR
    ds[/"Olist dataset publisher"/] -->|CSV files| p0(("0 Olist Lakehouse"))
    eng[/"Engineer"/] -->|profile choice, configuration| p0
    p0 -->|run status, check results| eng
    an[/"Analyst"/] -->|metric requests| p0
    p0 -->|dashboards, metrics| an
```

## Диаграмма потоков данных, уровень 1

```mermaid
flowchart LR
    subgraph ext["External entities"]
        E1[/"Olist dataset publisher"/]
        E2[/"Engineer"/]
        E3[/"Analyst"/]
    end
    subgraph p["Processes"]
        P1(("1 Acquire dataset"))
        P2(("2 Replay events"))
        P3(("3 Load tables"))
        P4(("4 Transform"))
        P5(("5 Validate"))
        P6(("6 Build marts"))
        P7(("7 Define metrics"))
        P8(("8 Visualise"))
    end
    subgraph d["Data stores"]
        D1[("D1 source files")]
        D2[("D2 event topics")]
        D3[("D3 lakehouse tables")]
        D4[("D4 serving marts")]
        D5[("D5 contracts and semantic model")]
    end
    E1 -->|CSV files| P1
    P1 --> D1
    D1 --> P2
    P2 -->|order events| D2
    D1 -->|batch| P3
    D2 -->|stream| P3
    E2 -->|profile, configuration| P3
    P3 -->|raw tables| D3
    P3 -->|run status| E2
    D3 --> P4
    P4 -->|core models| D3
    D3 --> P5
    D5 -->|contracts| P5
    P5 -->|check results| E2
    D3 --> P6
    P6 -->|marts| D4
    D4 --> P7
    D5 -->|metric definitions| P7
    P7 -->|metrics| P8
    D4 --> P8
    E3 -->|metric requests| P8
    P8 -->|dashboards, metrics| E3
```

## Активность: цикл SDD

```mermaid
flowchart TD
    a(["idea or request"]) --> b{"covered by an<br/>approved spec?"}
    b -->|yes| g
    b -->|no| c["write or extend spec.md"]
    c --> d{"open questions<br/>without a default?"}
    d -->|yes| e["ask the owner,<br/>add rows to OPEN-QUESTIONS"] --> c
    d -->|no| f{"owner approves?"}
    f -->|no| c
    f -->|yes| g["write plan.md:<br/>constitution check, stack, ADR links"]
    g --> h["write tasks.md"]
    h --> i["implement one task, commit"]
    i --> j{"tasks left?"}
    j -->|yes| i
    j -->|no| k{"'Done when' items pass?"}
    k -->|no| h
    k -->|yes| l["update diagrams, ROADMAP, CHANGELOG"]
    l --> m(["pull request"])
```

## Активность: запуск профиля

Поведение, обещанное в README, в том виде, в каком его требует [спецификация 001](../../specs/001-local-core-profiles/spec.ru.md).

```mermaid
flowchart TD
    a(["make run"]) --> b{".env exists?"}
    b -->|no| c["stop: run make init,<br/>then fill the keys"]
    b -->|yes| d{"required keys set?"}
    d -->|no| e["stop: name the missing keys<br/>and the template"]
    d -->|yes| f["resolve the requested profile"]
    f --> g["start only that profile's services"]
    g --> h{"services healthy?"}
    h -->|no| i["stop: name the failing service<br/>and how to read its logs"]
    h -->|yes| j["generate scripts/run/index.html"]
    j --> k["open the page in a browser"]
    k --> l(["profile is running"])
```

## Активность: обновление пина сабмодуля

Процедура: [`../runbooks/submodules.ru.md`](../runbooks/submodules.ru.md).

```mermaid
flowchart TD
    a(["a setup needs a change"]) --> b["branch and commit inside setups/NAME"]
    b --> c["push the setup branch,<br/>open its pull request"]
    c --> d{"merged into the<br/>setup's main?"}
    d -->|no| c
    d -->|yes| e["in the parent: check out the<br/>merged commit in setups/NAME"]
    e --> f["stage setups/NAME on a parent branch"]
    f --> g["commit: chore(000): bump NAME"]
    g --> h["parent pull request"]
    h --> i(["pin updated"])
```

## Последовательность: одна пакетная загрузка

В первом профиле оркестратора нет ([вопрос 4](../OPEN-QUESTIONS.ru.md)): загрузку там запускает цель `make`.

```mermaid
sequenceDiagram
    actor E as Engineer
    participant M as make run
    participant O as Make target or orchestrator
    participant S as Spark
    participant I as Iceberg tables
    participant D as dbt
    participant C as ClickHouse
    participant B as Metabase
    E->>M: start the batch profile
    M-->>E: run page with service URLs
    E->>O: trigger the load
    O->>S: submit the load job
    S->>I: write raw tables
    O->>D: build models, run tests
    D->>I: read raw tables, build core models
    D->>C: build marts
    Note over D,C: the plan of spec 001 names the engine that runs dbt and how the marts reach ClickHouse
    E->>B: open the dashboard
    B->>C: query the marts
    C-->>B: rows
```

## Жизненный цикл спецификации

```mermaid
stateDiagram-v2
    [*] --> draft
    draft --> approved: owner approves, no open markers
    approved --> in_progress: plan and tasks written
    in_progress --> in_review: every task checked or deferred
    in_review --> in_progress: criteria not met
    in_review --> done: owner accepts
    draft --> superseded: replaced
    approved --> superseded: replaced
    done --> superseded: replaced by a newer spec
    done --> [*]
    superseded --> [*]
```

[EN](diagrams.md) | **RU**
