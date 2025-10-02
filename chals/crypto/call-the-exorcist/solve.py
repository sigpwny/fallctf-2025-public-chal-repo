def xor_bytes(data: bytes, key: bytes) -> bytes:
    return bytes(a ^ b for a, b in zip(data, key))

def main():
    encrypted_flag = b'1}\x18\x11D^\x02|Bf\x185\x1eq0_\x18Ekq\x12_\x1bx6u\t\x1bsl'
    filename = "keys.txt"

    result = encrypted_flag

    with open(filename, "rb") as f:
        for line in f:
            line = line.strip()
            result = xor_bytes(result, line)
            print(result)

    print(result)

if __name__ == "__main__":
    main()