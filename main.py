class PipelineDataProcessor:
    def __init__(self):
        self.pipeline = []

    def add_step(self, step):
        self.pipeline.append(step)

    def process(self, data):
        result = data
        for step in self.pipeline:
            result = step(result)
        return result

class Step:
    def __init__(self, func):
        self.func = func

    def __call__(self, data):
        return self.func(data)

def filter_data(data, condition):
    return [item for item in data if condition(item)]

def transform_data(data, func):
    return [func(item) for item in data]

def aggregate_data(data, func):
    return func(data)

def main():
    processor = PipelineDataProcessor()

    # 1. Filter data
    processor.add_step(Step(lambda data: filter_data(data, lambda x: x > 0)))

    # 2. Transform data
    processor.add_step(Step(lambda data: transform_data(data, lambda x: x * 2)))

    # 3. Aggregate data
    processor.add_step(Step(lambda data: aggregate_data(data, sum)))

    data = [1, -2, 3, -4, 5]
    result = processor.process(data)
    print(result)

if __name__ == "__main__":
    main()
```

Kodda quyidagi funksiyalar mavjud:

- `filter_data`: Foydalanuvchi kiritgan ma'lumotlarni filter qiladi.
- `transform_data`: Foydalanuvchi kiritgan ma'lumotlarni transform qiladi.
- `aggregate_data`: Foydalanuvchi kiritgan ma'lumotlarni agregatsiya qiladi.
- `PipelineDataProcessor`: Pipeline ma'lumotlarni qayta ishlash uchun yaratilgan.
- `Step`: Pipeline ma'lumotlarni qayta ishlash uchun yaratilgan.
- `main`: Pipeline ma'lumotlarni qayta ishlash uchun yaratilgan.
