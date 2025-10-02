from Crypto.Cipher import AES

plaintext = b'pwnypwnypwnypwny'
ciphertext = bytes.fromhex("9ab0d84d0068fde654b69270137dd537")

middles = [b'\0' * 16] * (2**24)

for i in range(2**24):
    key = b'\0'*13 + i.to_bytes(3, 'big')
    cipher = AES.new(key, AES.MODE_ECB)
    middles[i] = cipher.decrypt(ciphertext)

midset = set(middles)

for i in range(2**24):
    key = b'\0'*13 + i.to_bytes(3, 'big')
    cipher = AES.new(key, AES.MODE_ECB)
    mid = cipher.encrypt(plaintext)
    if mid in midset:
        print(hex(i), hex(middles.index(mid)))
