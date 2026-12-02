"""Jednostavni Bloom filter za demonstraciju osnovnog principa rada."""
import hashlib


class BloomFilter:
    def __init__(self, size_bits: int, hash_count: int):
        if not isinstance(size_bits, int) or isinstance(size_bits, bool) or size_bits <= 0:
            raise ValueError("Broj bitova mora biti pozitivan cijeli broj.")
        if not isinstance(hash_count, int) or isinstance(hash_count, bool) or hash_count <= 0:
            raise ValueError("Broj hash funkcija mora biti pozitivan cijeli broj.")
        self.size_bits = size_bits
        self.hash_count = hash_count
        self._bits = bytearray((size_bits + 7) // 8)

    def positions(self, value: str) -> list[int]:
        """Odredi pozicije za tekst koristeći SHA-256 i indeks hash funkcije."""
        if not isinstance(value, str):
            raise TypeError("Vrijednost mora biti tekst.")
        encoded = value.encode("utf-8")
        return [
            int.from_bytes(hashlib.sha256(i.to_bytes(8, "big") + encoded).digest(), "big")
            % self.size_bits
            for i in range(self.hash_count)
        ]

    def add(self, value: str) -> None:
        for position in self.positions(value):
            self._bits[position // 8] |= 1 << (position % 8)

    def might_contain(self, value: str) -> bool:
        return all(self._bits[p // 8] & (1 << (p % 8)) for p in self.positions(value))

    def bit_string(self) -> str:
        """Prikaži bitove redom od pozicije 0 do pozicije m-1."""
        return "".join("1" if self._bits[p // 8] & (1 << (p % 8)) else "0"
                       for p in range(self.size_bits))
