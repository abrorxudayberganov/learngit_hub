# Context Manager

# with ip




# Custom Context Manager

# class ContextManager:
#     def __init__(self):
#         print('Init method calling') #1 
#         pass
    
#     def __enter__(self):
#         print('Enter method calling') #2
    
#     def __exit__(self,exc_type, exc_val, exc_tb): #4
#         print('Exit method calling')
        
        
        
# with ContextManager() as context:
#     print('With statement calling') # 3


# open(file='data.txt',mode='r')
    

    
class FileManager:
    def __init__(self,file_path,mode = 'r'):
        self.file_path = file_path
        self.mode = mode
        self.file = None
        
    def __enter__(self):
        self.file = open(self.file_path,self.mode)
        return self.file
        
    
    def __exit__(self,exc_type, exc_val, exc_tb):
        if self.file:
            if not self.file.closed:
                self.file.close()
                

with FileManager('data.txt','w') as f:
    f.write('Hello')


# Context Manager

# with ip




# Custom Context Manager

# class ContextManager:
#     def __init__(self):
#         print('Init method calling') #1 
#         pass
    
#     def __enter__(self):
#         print('Enter method calling') #2
    
#     def __exit__(self,exc_type, exc_val, exc_tb): #4
#         print('Exit method calling')
        
        
        
# with ContextManager() as context:
#     print('With statement calling') # 3


# open(file='data.txt',mode='r')
    


# class FileManager:
#     def __init__(self,file_path,mode = 'r'):
#         self.file_path = file_path
#         self.mode = mode
#         self.file = None
        
#     def __enter__(self):
#         self.file = open(self.file_path,self.mode)
#         return self.file
        
    
#     def __exit__(self,exc_type, exc_val, exc_tb):
#         if self.file:
#             if not self.file.closed:
#                 self.file.close()
                

# with FileManager('data.txt','w') as f:
#     f.write('Hello')


import psycopg2

db_info = {
    "database":"blog",
    "user":"postgres",
    "password":"admin123",
    "host":"localhost",
    "port":"5432"
    
}

class DBConnect:
    def __init__(self,db_info):
        self.db_info = db_info
        self.conn = None
        self.cursor = None
    
    def __enter__(self):
        self.conn = psycopg2.connect(**self.db_info)
        self.cur = self.conn.cursor()
        return self.cur
    
    def __exit__(self,exc_type, exc_val, exc_tb):
        if exc_type:
            self.conn.rollback()
        else:
            self.conn.commit()
        
        self.cur.close()
        self.conn.close()
        
        
with DBConnect(db_info) as cur:
    # insert_query = "insert into category(title) values('test');"
    # cur.execute(insert_query)
    
    select_category_query = 'select * from category;'
    cur.execute(select_category_query)
    categories = cur.fetchall()
    for category in categories:
        print(category)
        


class Product:
    def __init__(self,name,description,price):
        pass

    def save():
        pass
    
    
product = Product()

product.save()