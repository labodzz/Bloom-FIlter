"""Mali, ponovljiv primjer umetanja i provjere članstva."""
from bloom_filter import BloomFilter


def main():
    bloom = BloomFilter(size_bits=16, hash_count=3)
    inserted = ["jabuka", "kruska", "banana"]
    print(f"Filter: m={bloom.size_bits} bitova, k={bloom.hash_count} hash funkcije")
    for value in inserted:
        bloom.add(value)
        print(f"Dodano: {value:8} pozicije={bloom.positions(value)} bitovi={bloom.bit_string()}")
    print("\nProvjera:")
    for value in ["jabuka", "banana", "sljiva", "visnja", "voce-10"]:
        result = "mozda postoji" if bloom.might_contain(value) else "sigurno ne postoji"
        actual = "dodan" if value in inserted else "nije dodan"
        print(f"{value:8}: {result}; stvarno: {actual} (pozicije {bloom.positions(value)})")
    print("\nvoce-10 je lazno pozitivan rezultat: nije dodan, ali svi njegovi bitovi su 1.")


if __name__ == "__main__":
    main()
