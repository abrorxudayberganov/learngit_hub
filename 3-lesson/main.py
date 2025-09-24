# basic syntax


# def numbers():
#     return 1


    
# def get_numbers():
#     yield 1
#     yield 2
#     yield 3
#     yield 4
    

# x_obj = get_numbers()

# # print(type(x_obj))
    
# print(next(x_obj))
# print(next(x_obj))
# print(next(x_obj))
# print(next(x_obj))
# print(next(x_obj))

# def programming_languages():
#     yield 'C++'
#     yield 'C#'
#     yield 'Python'
#     yield 'Java'
#     yield 'Rust'
#     yield 'JS'
    

# gen = programming_languages()

# for i in gen:
#     print(i)
    
    
# def square(n):
#     for i in range(1,n+1):
#         yield i**2
        
        
# my_gen = square(100)
# # print(next(my_gen))
# # print(next(my_gen))
# # print(next(my_gen))
# # print(next(my_gen))
# for i in my_gen:
#     print(i)


# my_list = [i**2 for i in range(1,101)]

# my_gen = (i**2 for i in range(1,101)) # generator comprehension


# # print(type(my_gen))
# print(next(my_gen))
# print(next(my_gen))
# print(next(my_gen))
# print(next(my_gen))
# print(next(my_gen))

# def infinitive():
#     a = 0
#     while True:
#         yield a
#         a+=1
        
        
# for i in infinitive():
#     print(i)


        
# def my_range(limit):
#     counter = 1
  
#     while counter <= limit:
#         yield counter  
#         counter += 1
        
# my_gen = my_range(100)


# for i in my_gen:
#     print(i)
    


# 1) 1 dan 100 gacha juft sonlarni generator orqali bajaring



# def juft_sonlar(limit):



    



    