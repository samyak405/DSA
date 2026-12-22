class MergeSort:
    """Sort a list using the merge sort algorithm."""

    def __init__(self, arr):
        self.arr = arr

    def sort(self):
        """Return a new list containing the elements in ascending order."""
        return self._merge_sort(self.arr)

    def _merge_sort(self, arr):
        # A list with zero or one element is already sorted.
        if len(arr) <= 1:
            return arr

        mid = len(arr) // 2

        # Divide the list into two halves and sort each half.
        left_half = self._merge_sort(arr[:mid])
        right_half = self._merge_sort(arr[mid:])

        # Combine the two sorted halves.
        return self._merge(left_half, right_half)

    def _merge(self, left, right):
        merged = []
        i = 0
        j = 0

        # Compare the front elements and take the smaller one.
        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                merged.append(left[i])
                i += 1
            else:
                merged.append(right[j])
                j += 1

        # Add any elements that remain in either half.
        merged.extend(left[i:])
        merged.extend(right[j:])

        return merged


if __name__ == "__main__":
    numbers = [38, 12, 27, 43, 9, 31, 18, 25]

    sorter = MergeSort(numbers)
    sorted_numbers = sorter.sort()

    print("Original array:", numbers)
    print("Sorted array:  ", sorted_numbers)
