class Solution:
    def encode(self, strs: list[str]) -> str:
        parts = []

        for text in strs:
            parts.append(f"{len(text)}#{text}")

        return "".join(parts)

    def decode(self, encoded: str) -> list[str]:
        result = []
        i = 0

        while i < len(encoded):
            separator = encoded.index("#", i)
            length = int(encoded[i:separator])

            start = separator + 1
            end = start + length

            result.append(encoded[start:end])
            i = end

        return result