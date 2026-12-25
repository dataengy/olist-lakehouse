**EN** | [RU](data-model.ru.md)

# Data model

## Source dataset

The project name points at the public Olist Brazilian E-Commerce dataset: orders placed on a
Brazilian marketplace, published as nine CSV files. This is an assumption until
[question 2](../OPEN-QUESTIONS.md) is closed; the same question covers how the files are obtained
and what the licence allows. The files are never committed ([constitution](../../specs/constitution.md), principle 7).

The tables and columns below are those of the published files, spelling included
(`product_name_lenght` is the publisher's spelling). They were written from the dataset's public
description and were *not verified* against downloaded files.

```mermaid
erDiagram
    CUSTOMERS ||--o{ ORDERS : places
    ORDERS ||--|{ ORDER_ITEMS : contains
    ORDERS ||--o{ ORDER_PAYMENTS : "paid by"
    ORDERS ||--o{ ORDER_REVIEWS : "reviewed in"
    PRODUCTS ||--o{ ORDER_ITEMS : "sold as"
    SELLERS ||--o{ ORDER_ITEMS : fulfils
    CATEGORY_TRANSLATION ||--o{ PRODUCTS : names
    GEOLOCATION }o..o{ CUSTOMERS : "zip code prefix"
    GEOLOCATION }o..o{ SELLERS : "zip code prefix"
    CUSTOMERS {
        string customer_id PK
        string customer_unique_id
        string customer_zip_code_prefix
        string customer_city
        string customer_state
    }
    ORDERS {
        string order_id PK
        string customer_id FK
        string order_status
        timestamp order_purchase_timestamp
        timestamp order_approved_at
        timestamp order_delivered_carrier_date
        timestamp order_delivered_customer_date
        timestamp order_estimated_delivery_date
    }
    ORDER_ITEMS {
        string order_id PK
        int order_item_id PK
        string product_id FK
        string seller_id FK
        timestamp shipping_limit_date
        decimal price
        decimal freight_value
    }
    ORDER_PAYMENTS {
        string order_id PK
        int payment_sequential PK
        string payment_type
        int payment_installments
        decimal payment_value
    }
    ORDER_REVIEWS {
        string review_id
        string order_id FK
        int review_score
        string review_comment_title
        string review_comment_message
        timestamp review_creation_date
        timestamp review_answer_timestamp
    }
    PRODUCTS {
        string product_id PK
        string product_category_name FK
        int product_name_lenght
        int product_description_lenght
        int product_photos_qty
        int product_weight_g
        int product_length_cm
        int product_height_cm
        int product_width_cm
    }
    SELLERS {
        string seller_id PK
        string seller_zip_code_prefix
        string seller_city
        string seller_state
    }
    GEOLOCATION {
        string geolocation_zip_code_prefix
        float geolocation_lat
        float geolocation_lng
        string geolocation_city
        string geolocation_state
    }
    CATEGORY_TRANSLATION {
        string product_category_name PK
        string product_category_name_english
    }
```

| Table | Source file | Grain | Notes |
|---|---|---|---|
| CUSTOMERS | `olist_customers_dataset.csv` | One row per order-level customer id | `customer_unique_id` identifies the person across orders |
| ORDERS | `olist_orders_dataset.csv` | One row per order | Five timestamps describe the order's life; they drive the event replay ([question 5](../OPEN-QUESTIONS.md)) |
| ORDER_ITEMS | `olist_order_items_dataset.csv` | One row per item of an order | Price and freight per item |
| ORDER_PAYMENTS | `olist_order_payments_dataset.csv` | One row per payment of an order | An order can be paid in several parts |
| ORDER_REVIEWS | `olist_order_reviews_dataset.csv` | One row per review | Free-text columns; `review_id` is not guaranteed unique |
| PRODUCTS | `olist_products_dataset.csv` | One row per product | Category names are in Portuguese |
| SELLERS | `olist_sellers_dataset.csv` | One row per seller | |
| GEOLOCATION | `olist_geolocation_dataset.csv` | Many rows per zip code prefix | No key; joins through the prefix are many-to-many |
| CATEGORY_TRANSLATION | `product_category_name_translation.csv` | One row per category | Portuguese to English |

## Layers (proposed)

The layer names are a default, not a decision ([question 8](../OPEN-QUESTIONS.md),
[ADR-0003](../adr/ADR-0003-lakehouse-stack.md)).

```mermaid
flowchart LR
    f[/"source files"/] --> raw[("raw<br/>as landed, Iceberg")]
    t[["event topics"]] --> raw
    raw --> core[("core<br/>cleaned, conformed, Iceberg")]
    core --> marts[("marts<br/>served, ClickHouse")]
    marts --> m["metrics<br/>semantic layer"]
```

| Layer | Holds | Written by | Read by |
|---|---|---|---|
| raw | Source tables as landed, plus load metadata | Batch load, stream ingestion | Transformations |
| core | Typed, deduplicated, conformed entities: orders, items, payments, reviews, customers, sellers, products | dbt | Marts, checks against contracts |
| marts | Aggregates and wide tables shaped for questions | dbt | Serving store, semantic layer, BI |

Data contracts in ODCS describe the source datasets and the served marts
([ADR-0006](../adr/ADR-0006-data-contracts-odcs.md)). The target model of the core and the marts
is not designed yet; it arrives with the plan of [spec 001](../../specs/001-local-core-profiles/spec.md).

**EN** | [RU](data-model.ru.md)
