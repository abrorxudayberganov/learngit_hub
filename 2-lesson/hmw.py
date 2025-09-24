'''
class InfinitiveIterator:
    def __init__(self,counter : int | None = None):
        self.counter = counter or 1    


    def __iter__(self):
        return self
    
    def __next__(self):
        current = self.counter
        self.counter += 1
        return current

infinitive = InfinitiveIterator()

print(next(infinitive))

for i in infinitive:
    print(i)
    
'''

class FibonacciIterator:
    def __init__(self,limit):
        self.a = 0
        self.b = 1
        self.index = 1
        self.limit = limit

        
    def __iter__(self):
        return self
    
    def __next__(self):
        if self.index > self.limit:
            raise StopIteration
        
        temp = self.a
        self.a , self.b = self.b , self.a + self.b 
        self.index += 1
        return temp
    
# fibo = FibonacciIterator(10)

# print(next(fibo))
# print(next(fibo))
# print(next(fibo))
# print(next(fibo))
# print(next(fibo))
# print(next(fibo))
# for i in fibo:
#     print(i)
# 0 1 1 2 3 5 8 13 21 34 55 ...