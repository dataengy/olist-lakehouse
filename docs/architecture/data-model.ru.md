[EN](data-model.md) | **RU**

# Модель данных

## Исходный датасет

Название проекта указывает на публичный датасет Olist Brazilian E-Commerce: заказы бразильского
маркетплейса, опубликованные в виде девяти CSV-файлов. Это допущение, пока не закрыт
[вопрос 2](../OPEN-QUESTIONS.ru.md); тот же вопрос охватывает способ получения файлов и то, что
разрешает лицензия. Файлы никогда не коммитятся ([конституция](../../specs/constitution.ru.md), принцип 7).

Таблицы и колонки ниже — те же, что в опубликованных файлах, включая написание
(`product_name_lenght` — написание издателя). Они совпадают с контрактом общего ядра,
[`contracts/olist.odcs.yaml`](https://github.com/dataengy/olist-lakehouse-core/blob/main/contracts/olist.odcs.yaml), колонка в
колонку. Перед загрузкой сетап сверяет заголовок каждого файла с этим контрактом.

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

| Таблица | Исходный файл | Зерно | Примечания |
|---|---|---|---|
| CUSTOMERS | `olist_customers_dataset.csv` | Одна строка на идентификатор покупателя уровня заказа | `customer_unique_id` обозначает человека во всех его заказах |
| ORDERS | `olist_orders_dataset.csv` | Одна строка на заказ | У 775 из 99 441 заказа нет позиций; обещанный срок доставки — всегда полночь. Пять временных меток описывают жизнь заказа; на них строится воспроизведение событий ([вопрос 5](../OPEN-QUESTIONS.ru.md)) |
| ORDER_ITEMS | `olist_order_items_dataset.csv` | Одна строка на позицию заказа | Цена и доставка по позиции |
| ORDER_PAYMENTS | `olist_order_payments_dataset.csv` | Одна строка на платёж по заказу | Заказ может оплачиваться несколькими частями |
| ORDER_REVIEWS | `olist_order_reviews_dataset.csv` | Одна строка на отзыв | Свободный текст с переводами строк внутри кавычек; ключ — `review_id` вместе с `order_id`, потому что 789 идентификаторов отзыва относятся к нескольким заказам |
| PRODUCTS | `olist_products_dataset.csv` | Одна строка на товар | Названия категорий на португальском; у 610 товаров категории нет, у 13 она без перевода |
| SELLERS | `olist_sellers_dataset.csv` | Одна строка на продавца | |
| GEOLOCATION | `olist_geolocation_dataset.csv` | Много строк на префикс почтового индекса | Ключа нет; соединения по префиксу дают «многие ко многим» |
| CATEGORY_TRANSLATION | `product_category_name_translation.csv` | Одна строка на категорию | С португальского на английский; в начале файла стоит BOM |

## Слои

Имена закреплены в [ADR-0009](../adr/ADR-0009-shared-core-repository.ru.md). Модели слоёв core и marts
лежат в dbt-пакете [общего ядра](https://github.com/dataengy/olist-lakehouse-core); движок, который хранит
слой, — дело сетапа. Топики событий и
семантический слой — *план*.

```mermaid
flowchart LR
    f[/"source files"/] --> raw[("raw<br/>as landed")]
    t[["event topics"]] --> raw
    raw --> core[("core<br/>cleaned, core_* views")]
    core --> marts[("marts<br/>served, fct_* and dim_* tables")]
    marts --> m["metrics<br/>semantic layer"]
```

| Слой | Что содержит | Кто пишет | Кто читает |
|---|---|---|---|
| raw | Девять исходных таблиц как загружены, по таблице на файл | Загрузчик сетапа | Трансформации |
| core | По модели на сущность: `core_orders`, `core_order_items`, `core_order_payments`, `core_order_reviews`, `core_customers`, `core_products`, `core_sellers`, `core_geolocation` | dbt | Витрины |
| marts | `fct_orders`, `fct_order_items`, `fct_daily_revenue`, `dim_customers`, `dim_products`, `dim_sellers` | dbt | Семантический слой, BI |

[ADR-0006](../adr/ADR-0006-data-contracts-odcs.ru.md) требует контракты ODCS для исходных датасетов и для
отдаваемых витрин. Первый есть в общем ядре; контракты витрин — *план*.

[EN](data-model.md) | **RU**
