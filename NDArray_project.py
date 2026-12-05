# NDArray_project


class NDArray:
    def __init__(self, shape, default_value=0):
        # بررسی معتبر بودن ابعاد
        if not isinstance(shape, tuple) or len(shape) == 0:
            raise ValueError("Shape must be a non-empty tuple")

        for dim in shape:
            if type(dim) != int or dim <= 0:
                raise ValueError("Dimensions must be positive integers")

        self.shape = shape
        self.ndim = len(shape)

        # محاسبه تعداد کل عناصر
        total_size = 1
        for dim in shape:
            total_size *= dim

        # حافظه خطی برای نگهداری داده‌ها
        self.data = [default_value] * total_size

    def _validate_indices(self, indices):
        # بررسی تعداد اندیس‌ها
        if not isinstance(indices, tuple):
            raise TypeError("Indices must be a tuple")

        if len(indices) != self.ndim:
            raise IndexError("Incorrect number of indices")

        # بررسی محدوده اندیس‌ها
        for i in range(self.ndim):
            if type(indices[i]) != int:
                raise TypeError("Indices must be integers")

            if indices[i] < 0 or indices[i] >= self.shape[i]:
                raise IndexError("Index out of range")

    def _calculate_offset(self, indices):
        self._validate_indices(indices)

        offset = 0

        for i in range(self.ndim):
            multiplier = 1

            for j in range(i + 1, self.ndim):
                multiplier *= self.shape[j]

            offset += indices[i] * multiplier

        return offset

    def assign(self, indices, value):
        offset = self._calculate_offset(indices)
        self.data[offset] = value

    def read(self, indices):
        offset = self._calculate_offset(indices)
        return self.data[offset]



arr = NDArray((2, 3, 4))

arr.assign((1, 2, 3), 100)

result = arr.read((1, 2, 3))
print(result)
print("Offset:", arr._calculate_offset((1, 2, 3)))
