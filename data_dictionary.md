# Zippto Night Owl — Data Dictionary

## 1. orders.csv
Main transaction dataset.

- order_id: Order identifier
- customer_id: Customer identifier
- store_id: Store identifier
- rider_id: Rider identifier
- city: City of the order
- created_at: Order timestamp
- source_system: Source of the order record
- status: Order status
- gmv: Gross merchandise value
- discount: Discount amount
- delivery_fee: Delivery fee
- promo_code: Applied promotional code
- promised_minutes: Promised delivery time
- delivered_minutes: Actual delivery time
- is_test: Indicates whether the order is a test order

## 2. customers.csv
Customer information.

- customer_id: Customer identifier
- city: Customer city
- signup_date: Customer registration date

## 3. stores.csv
Store information.

- store_id: Store identifier
- city: Store city
- night_enabled: Whether the store supports night delivery

## 4. riders.csv
Rider information.

- rider_id: Rider identifier
- city: Rider city

## 5. experiment_assignment.csv
Experiment allocation.

- customer_id: Customer identifier
- experiment_group: Free delivery or control
- assigned_at: Experiment assignment date

## 6. cost_sheet.json
Business cost assumptions.

## 7. cost_rider_by_hour.csv
Rider cost per order by hour.