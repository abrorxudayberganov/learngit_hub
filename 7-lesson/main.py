# #  , multithreading , multiprocessing , asynxron function , request , project

# # decorators , request => 7 - dars
# # multi threading ,multiprocessing  => 8 - dars
# # asynxron function =>  9 - dars 

# # views  , modellar keling .


# # @property
# # @staticmethod
# # @classmethod

# # decarators => asosiy funksiyaga qoshimcha funksiya yukledi



# # @timer 
# # def my_func():
# #     pass


# # @property
# # def salary(self):
# #     return self._salary


# # def info(func):
# #     def wrapper(*args,**kwargs):
# #         print('funksiya boshlandi.....')
# #         result = func(*args,**kwargs)
# #         print('funksiya tugadi....')
# #         return result
    
# #     return wrapper

        
        
    
# # @info
# # def add(x,y):
# #     return x + y



# # result = add(2,3)


# # print(result)



# # def parent():
# #     print("Printing from parent()")

# #     def first_child():
# #         print("Printing from first_child()")

# #     def second_child():
# #         print("Printing from second_child()")

# #     second_child()
# #     first_child()
    
    
# # parent()

# # def my_decorator(func):
# #     def wrapper():
# #         print("Funksiya ishlashidan oldin kod...")
# #         func()
# #         print("Funksiya ishlagandan keyin kod...")
        
# #     return wrapper

# # @my_decorator
# # def say_hello():
# #     print("Hello Mr")
    
# # say_hello()
    
    
# # say_hello vs say_hello()

# import time 
# from datetime import datetime
# # SMTP => 

# # def timing(func):
# #     def wrapper(*args, **kwargs):
# #         start_at = datetime.now()
# #         result = func(*args,**kwargs)
# #         end_at = datetime.now()
# #         diffirence_time = end_at - start_at
# #         print(f"This function take {diffirence_time.seconds} seconds")
# #         return result

# #     return wrapper
        


# # @timing
# # def sending_email(name):
# #     time.sleep(2)
    
# #     return f"""
# #             Hello Mr{name.title()}.
# #             We sent some data to your gmail account.
# #             Please verify your account
# #             """
            
        
# # result = sending_email('Jasur')
# # print(result)


# # def upper_case():
# #     """
    
# #     """
# #     pass



# # def say_someone(name):
# #     return name


# # say_someone('john') # JOHN

# def upper_case(func):
#     def wrapper(*args, **kwargs):
#         result = func(*args, **kwargs)
#         if not isinstance(result,str):
#             raise Exception('Name must be str')
#         return result.upper()
#     return wrapper

# @upper_case
# def say_someone(name):
#     return name
   
# result = say_someone('john')
# print(result)



# import requests

# # url = 'https://jsonplaceholder.typicode.com/comments'

# # response = requests.get(url)

# # comments = response.json()

# # print(comments[0])

# # if response.status_code == 200:
# #     print(response.json())
    
# # else:
# #     print("Invalid url")

# # 201

# # 204 => No content

# for comment in comments:
#     pass # database save




