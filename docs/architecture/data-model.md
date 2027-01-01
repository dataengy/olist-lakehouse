**EN** | [RU](data-model.ru.md)

# Data model

## Source dataset

The project name points at the public Olist Brazilian E-Commerce dataset: orders placed on a
Brazilian marketplace, published as nine CSV files. This is an assumption until
[question 2](../OPEN-QUESTIONS.md) is closed; the same question covers how the files are obtained
and what the licence allows. The files are never committed ([constitution](../../specs/constitution.md), principle 7).

The tables and columns below are those of the published files, spelling included
(`product_name_lenght` is the publisher's spelling). They match the contract of the shared core,
[`contracts/olist.odcs.yaml`](https://github.com/dataengy/olist-lakehouse-core/blob/main/contracts/olist.odcs.yaml), column by
column. A setup compares the header of every file with that contract before it loads the file.

```mermaid
erDiagram
    CUSTOMERS ||--o{ ORDERS : places
    ORDERS ||--o{ ORDER_ITEMS : contains
    ORDERS ||--o{ ORDER_PAYMENTS : "paid by"
    ORDERS ||--o{ ORDER_REVIEWS : "reviewed in"
    PRODUCTS ||--o{ ORDER_ITEMS : "sold as"
    SELLERS ||--o{ ORDER_ITEMS : fulfils
    CATEGORY_TRANSLATION |o--o{ PRODUCTS : names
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
        string review_id PK
        string order_id PK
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
| ORDERS | `olist_orders_dataset.csv` | One row per order | 775 of 99,441 orders have no items; the estimated delivery is always midnight. Five timestamps describe the order's life; they drive the event replay ([question 5](../OPEN-QUESTIONS.md)) |
| ORDER_ITEMS | `olist_order_items_dataset.csv` | One row per item of an order | Price and freight per item |
| ORDER_PAYMENTS | `olist_order_payments_dataset.csv` | One row per payment of an order | An order can be paid in several parts |
| ORDER_REVIEWS | `olist_order_reviews_dataset.csv` | One row per review | Free-text columns with line breaks inside quotes; the key is `review_id` with `order_id`, because 789 review ids belong to more than one order |
| PRODUCTS | `olist_products_dataset.csv` | One row per product | Category names are in Portuguese; 610 products have no category, 13 have one without a translation |
| SELLERS | `olist_sellers_dataset.csv` | One row per seller | |
| GEOLOCATION | `olist_geolocation_dataset.csv` | Many rows per zip code prefix | No key; joins through the prefix are many-to-many |
| CATEGORY_TRANSLATION | `product_category_name_translation.csv` | One row per category | Portuguese to English; the file starts with a byte order mark |

## Layers

The names are fixed by [ADR-0009](../adr/ADR-0009-shared-core-repository.md). The models of the core and
mart layers live in the dbt package of the [shared core](https://github.com/dataengy/olist-lakehouse-core);
the engine that stores a layer belongs to the setup. Event topics
and the semantic layer are *planned*.

```mermaid
flowchart LR
    f[/"source files"/] --> raw[("raw<br/>as landed")]
    t[["event topics"]] --> raw
    raw --> core[("core<br/>cleaned, core_* views")]
    core --> marts[("marts<br/>served, fct_* and dim_* tables")]
    marts --> m["metrics<br/>semantic layer"]
```

| Layer | Holds | Written by | Read by |
|---|---|---|---|
| raw | The nine source tables as landed, one table per file | The loader of the setup | Transformations |
| core | One model per entity: `core_orders`, `core_order_items`, `core_order_payments`, `core_order_reviews`, `core_customers`, `core_products`, `core_sellers`, `core_geolocation` | dbt | Marts |
| marts | `fct_orders`, `fct_order_items`, `fct_daily_revenue`, `dim_customers`, `dim_products`, `dim_sellers` | dbt | Semantic layer, BI |

[ADR-0006](../adr/ADR-0006-data-contracts-odcs.md) asks for ODCS contracts of the source datasets and of the
served marts. The first exists in the shared core; the contracts of the marts are *planned*.

**EN** | [RU](data-model.ru.md)
