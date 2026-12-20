class RetailItem:
    def __init__(self, product, expense, sale_price, units):
        '''
            intialize the variables of product and quantity

            Parameter:
            product: product name
            expense: expense amount
            sale_price: the price for the customer
            units: the quantity

            Return:
            none
                '''
        self.product = product
        self.expense = float(expense)
        self.sale_price = float(sale_price)
        self.units = int(units)

    def get_product(self):
        """
        return the product name

        Parameter:
        None

        Return:
            the product name
        """
        return self.product
    def get_expense(self):
        """
                return the expense amount

                Parameter:
                None

                Return:
                    the expense amount
                """
        return self.expense
    def get_sale_price(self):
        """
                return the sale price

                Parameter:
                None

                Return:
                    the sale price
                """
        return self.sale_price
    def get_units(self):
        """
                return the units

                Parameter:
                None

                Return:
                    the units
                """
        return self.units

    def set_product(self, product):
        '''
        set the product name

        Parameter:
        product(retailitem): product name

        Return:
        None
        '''
        self.product = product
    def set_expense(self, expense):
        '''
                set the expense

                Parameter:
                expense(float): the new expense

                Return:
                None
                '''
        self.expense = float(expense)
    def set_sale_price(self, sale_price):
        '''
                set the sale price

                Parameter:
                sale_price(float): the new sale price

                Return:
                None
                '''
        self.sale_price = float(sale_price)
    def set_units(self, units):
        '''
            set the quantity

                Parameter:
                units(int): the new quantity unit

                Return:
                None
            '''
        self.units = int(units)

    def get_profit(self):
        '''
        Calculate the profit and return

        Parameter:
        none

        Return:
        the profit of the product
        '''
        return (self.sale_price - self.expense) * self.units

    def __str__(self):
        '''
                return the prduct name, expense, sale_price, and quantity

                Parameter:
                none

                Return:
                the product name, expense, sale_price, and quantity
                '''
        return (
            f"Product: {self.product}\n"
            f"Expense: ${self.expense:.2f}\n"
            f"Sale Price: ${self.sale_price:.2f}\n"
            f"Quantity: {self.units}"
        )