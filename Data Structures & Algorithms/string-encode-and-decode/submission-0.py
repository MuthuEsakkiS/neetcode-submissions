class Solution:

    def encode(self, strs: List[str]) -> str:

        return "".join(f"{len(s)}#{s}"for s in strs)

    def decode(self, s: str) -> List[str]:

        start, end = 0, len(s)
        decoded: list[str] = []

        while start < end:
            hash_index = s.index("#", start)
            length = int(s[start:hash_index])
            payload_start = hash_index + 1
            payload_end = payload_start + length
            decoded.append(s[payload_start:payload_end])
            start = payload_end
        return decoded
