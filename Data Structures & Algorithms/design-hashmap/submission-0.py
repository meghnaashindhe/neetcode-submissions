class MyHashMap:
    def __init__(self):
        self.bucket_count = 1009
        self.buckets = [[] for _ in range(self.bucket_count)]

    def put(self, key: int, value: int) -> None:
        bucket = self.buckets[key % self.bucket_count]

        for i, (stored_key, stored_value) in enumerate(bucket):
            if stored_key == key:
                bucket[i] = (key, value)
                return

        bucket.append((key, value))

    def get(self, key: int) -> int:
        bucket = self.buckets[key % self.bucket_count]

        for stored_key, stored_value in bucket:
            if stored_key == key:
                return stored_value

        return -1

    def remove(self, key: int) -> None:
        bucket = self.buckets[key % self.bucket_count]

        for i, (stored_key, stored_value) in enumerate(bucket):
            if stored_key == key:
                bucket.pop(i)
                return