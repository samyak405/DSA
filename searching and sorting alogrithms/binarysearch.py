class Binary:

    def __init__(self, roll_number):
        self.roll_number = roll_number

    def binary_search(self, target):

        low = 0
        high = len(self.roll_number) - 1

        while low <= high:

            mid = (low + high) // 2

            if self.roll_number[mid] == target:
                return mid

            elif self.roll_number[mid] < target:
                low = mid + 1

            else:
                high = mid - 1

        return -1


roll_number = [22, 55, 6, 56, 4, 46]

roll_number.sort()

b = Binary(roll_number)

target = 6

result = b.binary_search(target)

if result != -1:
    print("Student found at index:", result)
else:
    print("Student not found")