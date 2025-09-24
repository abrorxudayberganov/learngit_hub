# KICHIK HARFLAR

# fruit = ["Olma", "Nok", "banan", "Anor", "Uzum", "shaftoli", "O'rik", "gilos", "limon", "Qulupnay"]

# def kichik_harflarda(fruits):
#     for i in fruits:
#         yield i.lower()


# for i in kichik_harflarda(fruit):
#     print(i)



# JUFT SONLAR

# def juft_sonlar():
#     for i in range(1, 101):
#         if i % 2 == 0:
#             yield i

# for i in juft_sonlar():
#     print(i)



# # FIBINACHI SONLAR
# def fibo():
#     a = 0
#     b = 1
#     while True:
#         yield a
#         a , b = b , a + b

# gen = fibo()

# for i in range(10):
#     print(next(gen))