from orders.order import Product, OrderItem, Order

products = {
    1: Product(product_id= 1, name= "test", price= 23.99),
    2: Product(product_id= 2, name= "test2", price= 17.99),
    3: Product(product_id= 3, name= "test3", price= 23.99),
}

order_items = {
    1: OrderItem(product_id= 1, quantity= 3, unit_price= products[1].price),
    2: OrderItem(product_id= 2, quantity= 2, unit_price= products[2].price),
    3: OrderItem(product_id= 3, quantity= 6, unit_price= products[3].price),
}

orders = {
    1: Order(order_id=1, customer_id=1, items=[order_items[1], order_items[2]]),
    2: Order(order_id=2, customer_id=2, items=[order_items[2], order_items[3]])
}