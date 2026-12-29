class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = ""
        for s in strs:
            encoded += f"{len(s)}#{s}"
        print(encoded)
        return encoded

    def decode(self, s: str) -> List[str]:
        decoded = []
        i = 0
        while i < len(s):
            delimiter = s.find('#', i)
            print(delimiter)
            length = int(s[i:delimiter])
            print(length)
            decoded.append(s[delimiter + 1 : delimiter + 1 + length])
            i = delimiter + 1 + length
            print(i)
        return decoded