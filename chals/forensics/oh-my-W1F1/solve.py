import struct
import binascii


def calculate_crc(chunk_type, chunk_data):
    crc_data = chunk_type + chunk_data
    return binascii.crc32(crc_data) & 0xFFFFFFFF


def parse_png_chunks(file_path):
    chunks = []

    with open(file_path, "rb") as f:
        png_header = f.read(8)
        if png_header != b"\x89PNG\r\n\x1a\n":
            raise ValueError("isn't PNG")

        while True:
            length_data = f.read(4)
            if len(length_data) != 4:
                break

            length = struct.unpack(">I", length_data)[0]

            chunk_type = f.read(4)
            if len(chunk_type) != 4:
                break

            chunk_data = f.read(length)
            if len(chunk_data) != length:
                break

            crc_data = f.read(4)
            if len(crc_data) != 4:
                break

            original_crc = struct.unpack(">I", crc_data)[0]

            chunks.append(
                {
                    "type": chunk_type,
                    "data": chunk_data,
                    "original_crc": original_crc,
                    "length": length,
                }
            )

            if chunk_type == b"IEND":
                break

    return chunks


def fix_png_crc(input_file, output_file=None):
    if output_file is None:
        output_file = input_file.replace(".png", "_fixed.png")

    chunks = parse_png_chunks(input_file)
    fixed_count = 0

    with open(output_file, "wb") as f:
        f.write(b"\x89PNG\r\n\x1a\n")

        for chunk in chunks:
            correct_crc = calculate_crc(chunk["type"], chunk["data"])

            if chunk["original_crc"] != correct_crc:
                print(
                    f"fix chunk {chunk['type'].decode('ascii', errors='ignore')}: "
                    f"original CRC={chunk['original_crc']:08X}, "
                    f"new CRC={correct_crc:08X}"
                )
                fixed_count += 1

            f.write(struct.pack(">I", chunk["length"]))
            f.write(chunk["type"])
            f.write(chunk["data"])
            f.write(struct.pack(">I", correct_crc))

    return fixed_count


def verify_png_crc(file_path):
    chunks = parse_png_chunks(file_path)
    corrupted_chunks = []

    for i, chunk in enumerate(chunks):
        correct_crc = calculate_crc(chunk["type"], chunk["data"])
        if chunk["original_crc"] != correct_crc:
            corrupted_chunks.append(
                {
                    "index": i,
                    "type": chunk["type"].decode("ascii", errors="ignore"),
                    "original_crc": f"{chunk['original_crc']:08X}",
                    "correct_crc": f"{correct_crc:08X}",
                }
            )

    return corrupted_chunks

if __name__ == "__main__":
    # by WireShark File -> Export Objects -> HTTP
    tmp_file = "secret_image.png"

    corrupted = verify_png_crc(tmp_file)

    if corrupted:
        for chunk in corrupted:
            print(
                f"  Chunk {chunk['index']} ({chunk['type']}): "
                f"{chunk['original_crc']} -> {chunk['correct_crc']}"
            )

        fix_png_crc(tmp_file)
