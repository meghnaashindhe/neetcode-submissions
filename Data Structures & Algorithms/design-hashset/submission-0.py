class MyHashSet:
    def __init__(self):
        self.bucket_count = 1009
        self.buckets = [[] for _ in range(self.bucket_count)]

    def add(self, key: int) -> None:
        bucket = self.buckets[key % self.bucket_count]

        if key not in bucket:
            bucket.append(key)

    def contains(self, key: int) -> bool:
        bucket = self.buckets[key % self.bucket_count]
        return key in bucket

    def remove(self, key: int) -> None:
        bucket = self.buckets[key % self.bucket_count]

        if key in bucket:
            bucket.remove(key)