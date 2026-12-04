from exceptions.product_exceptions import InvalidPriceError


class Product:
    def __init__(self, id, name, price, brand, description, category, product_photo, status = 'disponivel'):
        self.id = id
        self.name = name
        self.price = price
        self.brand = brand
        self.description = description
        self.category = category
        self.product_photo = product_photo
        self.status = status 

    def change_price(self, new_price:float):
        if float(new_price)<=0:
            raise InvalidPriceError('preco invalido, por favor digite um preco valido.')
        self.price = new_price

    def change_product_status(self, new_status):
        self.status = new_status
        
        