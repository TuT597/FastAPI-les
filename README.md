## Domains

### Customers
  - "/customers"
    #### GETS:
    - "/{id}"
    - "/{firstName}"
    - "/{lastName}"
    - "/{age}"
    - "/{gender}"
    #### POST:
    - "/{customer}"

### Products
  - "/products"
    #### GETS:
    - "/{id}"
    - "/{category}"
    #### POST:
    - "/{product}"

### Payments
  - "/payments"
    #### GETS:
    - "/{id}"
    #### POST:
    - "/{payment}"

### Orders
  - "/orders"
    #### GETS:
    - "/{id}"
    - "/{customer_id}"
    - "/{product_id}"
    #### POST:
    - "/{order}"

### Invoices
  - "/invoices"
    #### GETS:
    - "/{id}"
    - "/{order_id}"
    - "/{customer_id}"
    #### POST:
    - "/{invoice}"

### Carts
  - "/carts"
    #### GETS:
    - "/{id}"
    - "/{items}"
    - "/{customer_id}"
    #### POST:
    - "/{id}/{item}"
