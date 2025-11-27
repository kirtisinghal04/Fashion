class Order:
    def __init__(self, user_id, products, total_price, status='pending'):
        self.user_id = user_id
        self.products = products
        self.total_price = total_price
        self.status = status