from Customers.Model import Customer

customers: dict[int, Customer] = {
    1: Customer(
        id=1,
        name="Bram",
        email="bram@hoi.nl",
        address="wegisweg 123"
    )
}