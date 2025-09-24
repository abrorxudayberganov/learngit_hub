# Iterator and iterable 

# range(1,1_000_000)

# self , next

# iterable => list , tuple , set , string

# [10,20,30,40,50]

# 

# for i in range(1,11):
#     pass


# numbers = [10,20,30,40,50]

# iterator = iter(numbers)

# print(next(iterator))
# print(next(iterator))
# print(next(iterator))
# print(next(iterator))
# print(next(iterator))
# print(next(iterator))

# print(type(iterator))


# languages = ['en','ru','fr','uz','kz','kg']

# it = iter(languages)

# # for i in it:
# #     print(i)


# my_numbers = [i for i in range(1,101)]
# iterator = iter(my_numbers)

# while True:
#     try:
#         print(next(iterator))
        
#     except StopIteration:
#         break
    
        

prog_langugaes = ['python','java','javascript','C++']

iterator = iter(prog_langugaes)
# print(next(iterator))
# print(next(iterator))
# print(next(iterator))
# print(next(iterator))


for i in iterator:
    print(i)


# Iterator and iterable 

# range(1,1_000_000)

# self , next

# iterable => list , tuple , set , string

# [10,20,30,40,50]

# 

# for i in range(1,11):
#     pass


# numbers = [10,20,30,40,50]

# iterator = iter(numbers)

# print(next(iterator))
# print(next(iterator))
# print(next(iterator))
# print(next(iterator))
# print(next(iterator))
# print(next(iterator))

# print(type(iterator))


# languages = ['en','ru','fr','uz','kz','kg']

# it = iter(languages)

# # for i in it:
# #     print(i)


# my_numbers = [i for i in range(1,101)] # iterable => __iter__
# iterator = iter(my_numbers) # iterator 

# # print(dir(my_numbers))
# print(dir(iterator)) # __iter__ , __next__
 
# while True:
#     try:
#         print(next(iterator))
        
#     except StopIteration:
#         break

# range(1,100)


# class MyRange:
#     def __init__(self,start,stop,step : int | None = None):
#         self.start = start
#         self.stop = stop
#         self.step = step or 1
        
#     def __iter__(self):
#         return self

#     def __next__(self):
#         if self.step > 0:
#             if self.start >= self.stop:
#                 raise StopIteration
            
#             current = self.start
#             self.start += self.step
#             return current

#         else: # self.step < 0
#             if self.start <= self.stop:
#                 raise StopIteration
#             current = self.start
#             self.start += self.step
#             return current
        
# my_range = MyRange(100,1,5)
# for i in my_range:
#     print(i) 
            
        # 10 - (-5)
            
        
    
# my_range = MyRange(100,1)
# # print(next(my_range))
# # print(next(my_range))
# # print(next(my_range))

# for i in my_range:
#     print(i)

# for i in range(5,100):
#     print(i)

# infinitive iterator => cheksiz 
# fibonacci sonlarni chiqarasiz