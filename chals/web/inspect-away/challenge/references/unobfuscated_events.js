// this has flag 8

const eventSource = new EventSource("/flag_events");

eventSource.onmessage = async (message) => {
    const [iv, ciphertext] = message.data.split(" ");

    const keyBytes = Uint8Array.fromHex("14fabf71f0bb6251e627a5455b65fb31cdb45abc066b740dc3bc7da1cc8baf25");
    const ivBytes = Uint8Array.fromHex(iv);
    const ciphertextBytes = Uint8Array.fromHex(ciphertext);

    const cryptoKey = await crypto.subtle.importKey(
        "raw",
        keyBytes,
        { name: "AES-CBC" },
        false,
        ["decrypt"]
    );

    const decrypted = await crypto.subtle.decrypt(
        { name: "AES-CBC", iv: ivBytes },
        cryptoKey,
        ciphertextBytes
    );

    const decoder = new TextDecoder();
    const plaintext = decoder.decode(decrypted);
};
