[EN](data-model.md) | **RU**

# Модель данных

## Исходный датасет

Название проекта указывает на публичный датасет Olist Brazilian E-Commerce: заказы бразильского
маркетплейса, опубликованные в виде девяти CSV-файлов. Это допущение, пока не закрыт
[вопрос 2](../OPEN-QUESTIONS.ru.md); тот же вопрос охватывает способ получения файлов и то, что
разрешает лицензия. Файлы никогда не коммитятся ([конституция](../../specs/constitution.ru.md), принцип 7).

Таблицы и колонки ниже — те же, что в опубликованных файлах, включая написание
(`product_name_lenght` — написание издателя). Они записаны по публичному описанию датасета и
*не проверены* на скачанных файлах.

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

| Таблица | Исходный файл | Зерно | Примечания |
|---|---|---|---|
| CUSTOMERS | `olist_customers_dataset.csv` | Одна строка на идентификатор покупателя уровня заказа | `customer_unique_id` обозначает человека во всех его заказах |
| ORDERS | `olist_orders_dataset.csv` | Одна строка на заказ | Пять временных меток описывают жизнь заказа; на них строится воспроизведение событий ([вопрос 5](../OPEN-QUESTIONS.ru.md)) |
| ORDER_ITEMS | `olist_order_items_dataset.csv` | Одна строка на позицию заказа | Цена и доставка по позиции |
| ORDER_PAYMENTS | `olist_order_payments_dataset.csv` | Одна строка на платёж по заказу | Заказ может оплачиваться несколькими частями |
| ORDER_REVIEWS | `olist_order_reviews_dataset.csv` | Одна строка на отзыв | Колонки со свободным текстом; уникальность `review_id` не гарантирована |
| PRODUCTS | `olist_products_dataset.csv` | Одна строка на товар | Названия категорий на португальском |
| SELLERS | `olist_sellers_dataset.csv` | Одна строка на продавца | |
| GEOLOCATION | `olist_geolocation_dataset.csv` | Много строк на префикс почтового индекса | Ключа нет; соединения по префиксу дают «многие ко многим» |
| CATEGORY_TRANSLATION | `product_category_name_translation.csv` | Одна строка на категорию | С португальского на английский |

## Слои (предложение)

Имена слоёв — значение по умолчанию, а не решение ([вопрос 8](../OPEN-QUESTIONS.ru.md),
[ADR-0003](../adr/ADR-0003-lakehouse-stack.ru.md)).

```mermaid
flowchart LR
    f[/"source files"/] --> raw[("raw<br/>as landed, Iceberg")]
    t[["event topics"]] --> raw
    raw --> core[("core<br/>cleaned, conformed, Iceberg")]
    core --> marts[("marts<br/>served, ClickHouse")]
    marts --> m["metrics<br/>semantic layer"]
```

| Слой | Что содержит | Кто пишет | Кто читает |
|---|---|---|---|
| raw | Исходные таблицы как загружены и метаданные загрузки | Пакетная загрузка, потоковый приём | Трансформации |
| core | Типизированные, дедуплицированные, согласованные сущности: заказы, позиции, платежи, отзывы, покупатели, продавцы, товары | dbt | Витрины, проверки по контрактам |
| marts | Агрегаты и широкие таблицы под конкретные вопросы | dbt | Хранилище витрин, семантический слой, BI |

Контракты данных в ODCS описывают исходные датасеты и отдаваемые витрины
([ADR-0006](../adr/ADR-0006-data-contracts-odcs.ru.md)). Целевая модель слоёв core и marts ещё
не спроектирована; она появится вместе с планом [спецификации 001](../../specs/001-local-core-profiles/spec.ru.md).

[EN](data-model.md) | **RU**
