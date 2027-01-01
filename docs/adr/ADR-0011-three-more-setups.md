**EN** | [RU](ADR-0011-three-more-setups.ru.md)

# ADR-0011. Three more setups: aws, azure-dbx, iceberg-trino-local

- Status: proposed
- Date: 2027-01-01

## Context

The project has six setups ([ADR-0001](ADR-0001-parent-repo-and-setup-submodules.md),
[ADR-0009](ADR-0009-shared-core-repository.md)). On 2027-01-01 the owner asked for three more: AWS with its current
managed lakehouse services, Azure Databricks, and a stack of Iceberg and Trino that runs on a laptop alone. Each one
exists as a private GitHub repository with a draft spec 001, an architecture page and a runbook stub. None is a
submodule, nothing is deployable.

What the vendors document (read on 2027-01-01, nothing was run):

- AWS: S3 Tables are reached through the Glue Data Catalog and its Iceberg REST endpoint
  ([S3 user guide](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-integrating-glue-endpoint.html)).
  AWS marks Step Functions Local as unsupported and recommends the TestState API
  ([Step Functions guide](https://docs.aws.amazon.com/step-functions/latest/dg/sfn-local.html)).
- AWS emulators: every LocalStack image needs an account and an auth token since 2026-03-23
  ([announcement](https://blog.localstack.cloud/localstack-single-image-next-steps)); MiniStack is MIT and needs neither
  ([repository](https://github.com/ministackorg/ministack)), its parity with AWS is *not verified*.
- Azure: Azurite does not support Azure Data Lake Storage Gen2
  ([Microsoft Learn](https://learn.microsoft.com/azure/storage/common/storage-use-azurite#differences-between-azurite-and-azure-storage)),
  and no local emulator of a Databricks workspace was found. Databricks Free Edition is serverless only and allows no
  custom storage ([limitations](https://learn.microsoft.com/azure/databricks/getting-started/free-edition-limitations)).
- Local object storage: the community edition of MinIO is distributed as source only
  ([repository](https://github.com/minio/minio)), so the store of the local setup is an open choice.

## Decision (proposed)

- Three setups are added under the rules of the other six: an own repository, an own `core/` submodule once there is
  code, an own spec 001, `make run` with a generated run page, settings from `.env` without defaults.

| Repository | Place in the parent | What it adds to the comparison |
|---|---|---|
| `olist-lakehouse-aws` | `setups/aws`, *planned* | Managed Iceberg tables and serverless engines of AWS |
| `olist-lakehouse-azure-dbx` | `setups/azure-dbx`, *planned* | Azure Databricks with Unity Catalog over ADLS Gen2 |
| `olist-lakehouse-iceberg-trino-local` | `setups/iceberg-trino-local`, *planned* | Iceberg with a REST catalog and Trino, with no cloud account |

- iceberg-trino-local is the local baseline. The architecture pages of aws and azure-dbx carry a parity table that says
  for every part whether it runs on macOS in full, approximately, or only in the cloud.
- A departure from [ADR-0003](ADR-0003-lakehouse-stack.md) (Trino, Athena or Databricks SQL in place of Spark and
  ClickHouse, Delta in place of Iceberg) stays an open question in the spec of that setup until the owner decides.
  This record does not change ADR-0003.
- `.gitmodules`, the README and the words "six setups" in the parent change only when the repositories are public:
  a clean clone of the public parent cannot fetch a private submodule.

## Consequences

- Plus: the same data and the same models can be compared on two more clouds and on a laptop without an account.
- Minus: nine setups have to stay in step with the core, and its SQL has to be proven on three more engines
  ([question 21](../OPEN-QUESTIONS.md)).
- Minus: iceberg-trino-local overlaps with the local core of [spec 001](../../specs/001-local-core-profiles/spec.md)
  ([question 20](../OPEN-QUESTIONS.md)).
- Minus: the cloud setups cost money; principle 11 of the [constitution](../../specs/constitution.md) asks for a
  ceiling and a teardown before the first deployment.

## Open points

- [Questions 20, 21 and 22](../OPEN-QUESTIONS.md), and the open questions in the three specs (aws 10, azure-dbx 8,
  iceberg-trino-local 10).
- When the three repositories become public; they are private while the specs are drafts.
- Which AWS emulator, which local object store, Delta or Iceberg on Databricks: *not decided*, see the specs.

The record becomes `accepted` when the owner has approved the three specs and the repositories are public.

**EN** | [RU](ADR-0011-three-more-setups.ru.md)
