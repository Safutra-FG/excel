import sys
import re

for line in sys.stdin:
    # Hapus spasi dan ubah ke huruf kecil
    line = line.strip().lower()
    # Pisahkan kata (hanya ambil alfabet)
    words = re.findall(r'[a-z]+', line)
    for word in words:
        # Format output: kata<tab>1
        print(f"{word}\t1")