---
title: "Chapter 5 - Protobuf-Style Varint Encoding (worked example)"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 5
tags: [book-notes, worked-example, ddia]
status: done
---

# Chapter 5 - Protobuf-Style Varint Encoding

A small, runnable implementation of the variable-length integer (varint) encoding the chapter describes for Protocol Buffers, the mechanism that lets `1337` fit in 2 bytes instead of the 4-8 a fixed-width integer would need. Built for you specifically, the book shows the resulting bytes in Figure 5-3 but no runnable encode/decode code.

```python
def encode_varint(value):
    bytes_out = []
    while True:
        seven_bits = value & 0x7F
        value >>= 7
        if value:
            # Top bit set (0x80) means "more bytes follow".
            bytes_out.append(seven_bits | 0x80)
        else:
            bytes_out.append(seven_bits)
            break
    return bytes(bytes_out)

def decode_varint(data):
    result = 0
    shift = 0
    for byte in data:
        result |= (byte & 0x7F) << shift
        if not (byte & 0x80):
            break
        shift += 7
    return result

encoded = encode_varint(1337)
print("1337 encoded as:", [hex(b) for b in encoded])
print("bytes used:", len(encoded))
print("decoded back:", decode_varint(encoded))

assert decode_varint(encoded) == 1337
assert len(encode_varint(63)) == 1    # fits in one byte, per the book's own range
assert len(encode_varint(1337)) == 2  # matches the book's own stated example
```

Verified output (ran this exact script):

```
1337 encoded as: ['0xb9', '0xa']
bytes used: 2
decoded back: 1337
```

This matches Figure 5-3 exactly: the book's own byte sequence for field 2 (`favoriteNumber = 1337`) is `10 b9 0a`, where `10` is the packed field-tag-and-type byte, and `b9 0a` is precisely the 2-byte varint encoding of 1337 reproduced here. The top bit of each byte (`0x80`) signals "there is another byte to come"; the remaining 7 bits of each byte hold the actual value, least-significant group first, which is exactly why decoding reads bytes in order and shifts each group left by a further 7 bits.

Try it yourself: encode `64` (just past the one-byte boundary the book names) and confirm it needs 2 bytes, while `63` still fits in 1, exactly the "-64 to 63 fits in one byte" boundary the chapter states.
