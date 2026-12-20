class Customer:
    def __init__(self, product, quantity):
        '''
            intialize the variables of product and quantity

                Parameter:
                product: the product of the product
                quantity: the quantity of the product

                Return:
                none
                '''
        self.product = product  # This should be a RetailItem object
        self.quantity = quantity

    def get_product(self):
        """
        return the product name

        Parameter:
        None

        Return:
        the product name
        """
        return self.product
    def get_quantity(self):
        """
        return the quantity

        Parameter:
        None

        Return:
        the quantity unit
        """
        return self.quantity
    def set_product(self, product):
        """
        update the product

        Parameter:
        product(retailitem): the product name

        Return:
        None
        """
        self.product = product
    def set_quantity(self, quantity):
        """
            update the quantity

            Parameter:
            quantity(int): the quantity unit

            Return:
            None
            """
        self.quantity = quantity


    def get_subtotal(self):
        '''
                Calculate the subtotal of the product

                Parameter:
                none

                Return:
                the subtotal, which is the price according to the product and the quantity
                '''
        return self.product.sale_price * self.quantity

    def get_tax(self):
        '''
                calculate the tax by taking 7% of the product price.

                Parameter:
                none

                Return:
                the tax of the product.
                '''
        return self.get_subtotal() * 0.07  # 7% tax

    def get_total(self):
        '''
                Calculate the customer's total money spent for the product

                Parameter:
                none

                Return:
                the customer's total money spent for the product.
                '''
        return self.get_subtotal() + self.get_tax()

    def generate_receipt(self):
        '''
                return the receipt of the customer

                Parameter:
                none

                Return:
                the receipt that contains the product, quantity, price, tax and the final price
                '''
        return (
            f"Receipt:\n"
            f"Product: {self.product.product}\n"
            f"Quantity: {self.quantity}\n"
            f"Price per unit: ${self.product.sale_price:.2f}\n"
            f"Subtotal: ${self.get_subtotal():.2f}\n"
            f"Tax (7%): ${self.get_tax():.2f}\n"
            f"Total: ${self.get_total():.2f}"
        )