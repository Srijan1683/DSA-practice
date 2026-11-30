"""1357. Apply Discount Every n Orders"""

"""Problem: https://leetcode.com/problems/apply-discount-every-n-orders/description/"""


class Cashier(object):

    def __init__(self, n, discount, products, prices):
        """
        :type n: int
        :type discount: int
        :type products: List[int]
        :type prices: List[int]
        """
        self.n = n
        self.discount = discount
        self.price = dict(zip(products,prices))
        self.count = 0

    def getBill(self, product, amount):
        """
        :type product: List[int]
        :type amount: List[int]
        :rtype: float
        """
        self.count += 1
        bill = 0
        for p,a in zip(product ,amount):
            bill += self.price[p] * a
        if self.count % self.n == 0:
            return bill * (100 - self.discount) / 100.0
        return float(bill)


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)