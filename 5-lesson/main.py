from db import DBConnect,db_info
from datetime import datetime


class Product:
    def __init__(
            self,
            name : str,
            price : float,
            description : str | None = None,
            created_at : datetime | None = None 
        ):
        
        self.name = name
        self.price  = price
        self.description = description
        self.created_at = created_at

    def save(self):
        with DBConnect(db_info) as cur:
            insert_data_query = '''
                insert into products(name,price,description)
                values (%s,%s,%s);
            '''
            data = (self.name,self.price,self.description)
            cur.execute(insert_data_query,data)
            
        print(f'Product => {self.name} successfully added')  
        
        
        
    @classmethod
    def product_list(cls):
        with DBConnect(db_info) as cur:
            select_products_query = '''select * from products; '''
            cur.execute(select_products_query)
            products = cur.fetchall()
            for product in products:
                print(product)
                
    @staticmethod
    def get_product(product_id):
        with DBConnect(db_info) as cur:
            select_product_query = '''select * from products where id = %s;'''
            cur.execute(select_product_query,(product_id,))
            product = cur.fetchone()
            print(product)
            
        
            
    

# product = Product('Iphone 17',1300,'asdasd')

# product.save()
# name = input('name : ')
# price = float(input('price : '))
# description = input('deription : ')

# product = Product(name=name,price=price,description=description)

# product.save()

# Product.product_list()
# Product.get_product(5)





# insert_data_query = '''
#                 insert into products(name,price,description)
#                 values (%s,%s,%s);
#             '''
            
            
            
# name = input('')
# description = input('')
# price = input('')

            
# data = (name,price,description)

# cur.execute(insert_data_query,data)