[EN](ADR-0011-three-more-setups.md) | **RU**

# ADR-0011. Ещё три сетапа: aws, azure-dbx, iceberg-trino-local

- Статус: proposed
- Дата: 2027-01-01

## Контекст

В проекте шесть сетапов ([ADR-0001](ADR-0001-parent-repo-and-setup-submodules.ru.md),
[ADR-0009](ADR-0009-shared-core-repository.ru.md)). 2027-01-01 владелец попросил ещё три: AWS с его нынешними
управляемыми сервисами lakehouse, Azure Databricks и стек Iceberg с Trino, который работает на одном ноутбуке. Каждый
существует как приватный репозиторий на GitHub с черновиком спецификации 001, страницей архитектуры и заготовкой
runbook. Ни один не подключён сабмодулем, развернуть пока нечего.

Что описывают поставщики (прочитано 2027-01-01, ничего не запускалось):

- AWS: к S3 Tables обращаются через Glue Data Catalog и его Iceberg REST endpoint
  ([руководство S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-integrating-glue-endpoint.html)).
  AWS называет Step Functions Local неподдерживаемым и советует TestState API
  ([руководство Step Functions](https://docs.aws.amazon.com/step-functions/latest/dg/sfn-local.html)).
- Эмуляторы AWS: любому образу LocalStack с 2026-03-23 нужны аккаунт и токен
  ([объявление](https://blog.localstack.cloud/localstack-single-image-next-steps)); MiniStack под MIT не требует ни того,
  ни другого ([репозиторий](https://github.com/ministackorg/ministack)), его соответствие AWS *не проверено*.
- Azure: Azurite не поддерживает Azure Data Lake Storage Gen2
  ([Microsoft Learn](https://learn.microsoft.com/azure/storage/common/storage-use-azurite#differences-between-azurite-and-azure-storage)),
  а локального эмулятора рабочего пространства Databricks не нашлось. В Databricks Free Edition есть только serverless
  и нельзя задать своё хранилище ([ограничения](https://learn.microsoft.com/azure/databricks/getting-started/free-edition-limitations)).
- Локальное объектное хранилище: community-редакция MinIO распространяется только в исходниках
  ([репозиторий](https://github.com/minio/minio)), поэтому хранилище локального сетапа ещё предстоит выбрать.

## Решение (предложение)

- Три сетапа добавляются по правилам остальных шести: свой репозиторий, свой сабмодуль `core/`, когда появится код,
  своя спецификация 001, `make run` со сгенерированной страницей запуска, настройки из `.env` без значений по умолчанию.

| Репозиторий | Место в родителе | Что добавляет к сравнению |
|---|---|---|
| `olist-lakehouse-aws` | `setups/aws`, *план* | Управляемые таблицы Iceberg и serverless-движки AWS |
| `olist-lakehouse-azure-dbx` | `setups/azure-dbx`, *план* | Azure Databricks с Unity Catalog поверх ADLS Gen2 |
| `olist-lakehouse-iceberg-trino-local` | `setups/iceberg-trino-local`, *план* | Iceberg с REST-каталогом и Trino без облачного аккаунта |

- iceberg-trino-local — локальная база для сравнения. На страницах архитектуры aws и azure-dbx есть таблица
  соответствия: для каждой части сказано, работает ли она на macOS полностью, приблизительно или только в облаке.
- Отступление от [ADR-0003](ADR-0003-lakehouse-stack.ru.md) (Trino, Athena или Databricks SQL вместо Spark и
  ClickHouse, Delta вместо Iceberg) остаётся открытым вопросом в спецификации этого сетапа, пока владелец не решит.
  Эта запись не меняет ADR-0003.
- `.gitmodules`, README и слова «шесть сетапов» в родителе меняются только тогда, когда репозитории станут
  публичными: чистый клон публичного родителя не получит приватный сабмодуль.

## Последствия

- Плюс: те же данные и те же модели можно сравнить ещё на двух облаках и на ноутбуке без аккаунта.
- Минус: девять сетапов нужно держать в согласии с ядром, а его SQL — подтвердить ещё на трёх движках
  ([вопрос 21](../OPEN-QUESTIONS.ru.md)).
- Минус: iceberg-trino-local пересекается с локальным ядром [спецификации 001](../../specs/001-local-core-profiles/spec.ru.md)
  ([вопрос 20](../OPEN-QUESTIONS.ru.md)).
- Минус: облачные сетапы стоят денег; принцип 11 [конституции](../../specs/constitution.ru.md) требует потолок
  расходов и удаление ресурсов до первого развёртывания.

## Открытые пункты

- [Вопросы 20, 21 и 22](../OPEN-QUESTIONS.ru.md) и открытые вопросы трёх спецификаций (aws — 10, azure-dbx — 8,
  iceberg-trino-local — 10).
- Когда три репозитория станут публичными; пока спецификации — черновики, они приватные.
- Какой эмулятор AWS, какое локальное объектное хранилище, Delta или Iceberg в Databricks: *не решено*, см. спецификации.

Запись становится `accepted`, когда владелец утвердит три спецификации и репозитории станут публичными.

[EN](ADR-0011-three-more-setups.md) | **RU**
