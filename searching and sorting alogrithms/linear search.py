class Searching :
    def __init__(self ,arr):
        self.arr = arr

    def linear_search(self, target):
        for i in range (len(self.arr)):
            if self.arr[i] == target:
                return i

        return -1

arr = [10,20,30,40,50,60]
ls = Searching(arr)

target = 40
result = ls.linear_search(target)

if result != -1:
    print("Element found at :",result)
else:
    print("Element not found") 
