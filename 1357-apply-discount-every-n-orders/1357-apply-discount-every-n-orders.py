class Cashier:

    def __init__(self, n, discount, products, prices):
        self.n = n
        self.discount = discount
        self.count = 0
        self.prices = dict(zip(products, prices))

    def getBill(self, product, amount):
        self.count += 1
        bill = 0

        for i in range(len(product)):
            bill += self.prices[product[i]] * amount[i]

        if self.count % self.n == 0:
            bill = bill * (100 - self.discount) / 100

        return float(bill)