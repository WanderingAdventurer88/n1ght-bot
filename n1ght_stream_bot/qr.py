"""Generátor QR kódov (len štandardná knižnica).

Používa sa na QR kód v Setupe dashboardu, ktorým si Ladislav otvorí
ovládanie bota v mobile. Zámerne bez externej závislosti a bez volania
cudzej služby (adresa tunela sa nikam neposiela).

Implementácia: byte režim, úroveň korekcie chýb M, verzie 1–10
(stačí na URL do ~213 bajtov), maska vybraná podľa penalizačných
pravidiel QR špecifikácie.
"""
from __future__ import annotations

# Tabuľky QR špecifikácie pre úroveň M, index = verzia (0 sa nepoužíva).
_ECC_PER_BLOCK = (0, 10, 16, 26, 18, 24, 16, 18, 22, 22, 26)
_NUM_BLOCKS = (0, 1, 1, 1, 2, 2, 4, 4, 4, 5, 5)
_ALIGNMENT = (
    (), (), (6, 18), (6, 22), (6, 26), (6, 30), (6, 34),
    (6, 22, 38), (6, 24, 42), (6, 26, 46), (6, 28, 50),
)
_MAX_VERSION = 10


def _total_codewords(version: int) -> int:
    result = (16 * version + 128) * version + 64
    if version >= 2:
        num_align = version // 7 + 2
        result -= (25 * num_align - 10) * num_align - 55
        if version >= 7:
            result -= 36
    return result // 8


def _data_codewords(version: int) -> int:
    return (_total_codewords(version)
            - _ECC_PER_BLOCK[version] * _NUM_BLOCKS[version])


def _gf_mul(x: int, y: int) -> int:
    result = 0
    for i in range(7, -1, -1):
        result = (result << 1) ^ ((result >> 7) * 0x11D)
        if (y >> i) & 1:
            result ^= x
    return result


def _rs_divisor(degree: int) -> list[int]:
    result = [0] * (degree - 1) + [1]
    root = 1
    for _ in range(degree):
        for i in range(len(result)):
            result[i] = _gf_mul(result[i], root)
            if i + 1 < len(result):
                result[i] ^= result[i + 1]
        root = _gf_mul(root, 0x02)
    return result


def _rs_remainder(data: list[int], divisor: list[int]) -> list[int]:
    result = [0] * len(divisor)
    for byte in data:
        factor = byte ^ result.pop(0)
        result.append(0)
        for i, coef in enumerate(divisor):
            result[i] ^= _gf_mul(coef, factor)
    return result


def _encode_data(data: bytes, version: int) -> list[int]:
    """Dátové codewordy vrátane ECC, prepletené po blokoch."""
    capacity_bits = _data_codewords(version) * 8
    bits: list[int] = []

    def append(value: int, length: int) -> None:
        for i in range(length - 1, -1, -1):
            bits.append((value >> i) & 1)

    append(0b0100, 4)  # byte režim
    append(len(data), 8 if version <= 9 else 16)
    for byte in data:
        append(byte, 8)
    append(0, min(4, capacity_bits - len(bits)))  # terminátor
    append(0, (-len(bits)) % 8)  # zarovnanie na bajt
    # Výplň striedaním EC/11 až do kapacity.
    pad_index = 0
    while len(bits) < capacity_bits:
        append(0xEC if pad_index % 2 == 0 else 0x11, 8)
        pad_index += 1
    data_cw = []
    for i in range(0, capacity_bits, 8):
        byte = 0
        for bit in bits[i:i + 8]:
            byte = (byte << 1) | bit
        data_cw.append(byte)

    num_blocks = _NUM_BLOCKS[version]
    ecc_len = _ECC_PER_BLOCK[version]
    short_block_len = len(data_cw) // num_blocks
    long_blocks = len(data_cw) % num_blocks
    divisor = _rs_divisor(ecc_len)
    blocks = []
    pos = 0
    for i in range(num_blocks):
        block_len = short_block_len + (1 if i >= num_blocks - long_blocks
                                       else 0)
        block = data_cw[pos:pos + block_len]
        pos += block_len
        blocks.append((block, _rs_remainder(block, divisor)))
    result = []
    for i in range(short_block_len + 1):
        for block, _ecc in blocks:
            if i < len(block):
                result.append(block[i])
    for i in range(ecc_len):
        for _block, ecc in blocks:
            result.append(ecc[i])
    return result


class _Qr:
    def __init__(self, version: int, mask: int):
        self.version = version
        self.mask = mask
        self.size = version * 4 + 17
        self.modules = [[False] * self.size for _ in range(self.size)]
        self.function = [[False] * self.size for _ in range(self.size)]

    def _set(self, x: int, y: int, dark: bool) -> None:
        if 0 <= x < self.size and 0 <= y < self.size:
            self.modules[y][x] = dark
            self.function[y][x] = True

    def draw_function_patterns(self) -> None:
        size = self.size
        for i in range(size):  # časové vzory
            self._set(6, i, i % 2 == 0)
            self._set(i, 6, i % 2 == 0)
        for dx, dy in ((3, 3), (size - 4, 3), (3, size - 4)):
            for dy2 in range(-4, 5):
                for dx2 in range(-4, 5):
                    dist = max(abs(dx2), abs(dy2))
                    self._set(dx + dx2, dy + dy2, dist != 2 and dist != 4)
        positions = _ALIGNMENT[self.version]
        for i, y in enumerate(positions):
            for j, x in enumerate(positions):
                if (i, j) in ((0, 0), (0, len(positions) - 1),
                              (len(positions) - 1, 0)):
                    continue  # rohy zaberajú finder vzory
                for dy in range(-2, 3):
                    for dx in range(-2, 3):
                        self._set(x + dx, y + dy,
                                  max(abs(dx), abs(dy)) != 1)
        self._draw_format_bits(0)  # rezervácia miest, prepíše sa neskôr
        if self.version >= 7:
            self._draw_version_bits()

    def _draw_format_bits(self, mask: int) -> None:
        data = (0b00 << 3) | mask  # úroveň M = 00
        rem = data
        for _ in range(10):
            rem = (rem << 1) ^ ((rem >> 9) * 0x537)
        bits = ((data << 10) | rem) ^ 0x5412

        def bit(i: int) -> bool:
            return ((bits >> i) & 1) != 0

        for i in range(6):
            self._set(8, i, bit(i))
        self._set(8, 7, bit(6))
        self._set(8, 8, bit(7))
        self._set(7, 8, bit(8))
        for i in range(9, 15):
            self._set(14 - i, 8, bit(i))
        for i in range(8):
            self._set(self.size - 1 - i, 8, bit(i))
        for i in range(8, 15):
            self._set(8, self.size - 15 + i, bit(i))
        self._set(8, self.size - 8, True)

    def _draw_version_bits(self) -> None:
        rem = self.version
        for _ in range(12):
            rem = (rem << 1) ^ ((rem >> 11) * 0x1F25)
        bits = (self.version << 12) | rem
        for i in range(18):
            dark = ((bits >> i) & 1) != 0
            self._set(self.size - 11 + i % 3, i // 3, dark)
            self._set(i // 3, self.size - 11 + i % 3, dark)

    def place_data(self, codewords: list[int]) -> None:
        bits = []
        for byte in codewords:
            for i in range(7, -1, -1):
                bits.append((byte >> i) & 1)
        i = 0
        right = self.size - 1
        while right >= 1:
            if right == 6:
                right = 5
            for vert in range(self.size):
                for dx in (0, -1):
                    x = right + dx
                    upward = ((right + 1) & 2) == 0
                    y = self.size - 1 - vert if upward else vert
                    if not self.function[y][x]:
                        bit = bits[i] if i < len(bits) else 0
                        self.modules[y][x] = bool(bit) != self._mask_bit(x, y)
                        i += 1
            right -= 2
        self._draw_format_bits(self.mask)

    def _mask_bit(self, x: int, y: int) -> bool:
        mask = self.mask
        if mask == 0:
            return (x + y) % 2 == 0
        if mask == 1:
            return y % 2 == 0
        if mask == 2:
            return x % 3 == 0
        if mask == 3:
            return (x + y) % 3 == 0
        if mask == 4:
            return (x // 3 + y // 2) % 2 == 0
        if mask == 5:
            return (x * y) % 2 + (x * y) % 3 == 0
        if mask == 6:
            return ((x * y) % 2 + (x * y) % 3) % 2 == 0
        return ((x + y) % 2 + (x * y) % 3) % 2 == 0

    def penalty(self) -> int:
        size = self.size
        modules = self.modules
        result = 0
        # Pravidlo 1: dlhé rovnaké behy v riadkoch a stĺpcoch.
        for lines in (modules, list(zip(*modules))):
            for line in lines:
                run_color, run_len = line[0], 1
                for cell in line[1:]:
                    if cell == run_color:
                        run_len += 1
                    else:
                        if run_len >= 5:
                            result += run_len - 2
                        run_color, run_len = cell, 1
                if run_len >= 5:
                    result += run_len - 2
        # Pravidlo 2: bloky 2x2 rovnakej farby.
        for y in range(size - 1):
            for x in range(size - 1):
                if (modules[y][x] == modules[y][x + 1]
                        == modules[y + 1][x] == modules[y + 1][x + 1]):
                    result += 3
        # Pravidlo 3: vzor podobný finderu 1:1:3:1:1 s voľným priestorom.
        pattern = (True, False, True, True, True, False, True)
        for lines in (modules, list(zip(*modules))):
            for line in lines:
                line = tuple(line)
                for i in range(size - 6):
                    if line[i:i + 7] == pattern:
                        before = i >= 4 and not any(line[i - 4:i])
                        after = (i + 11 <= size
                                 and not any(line[i + 7:i + 11]))
                        if before or after:
                            result += 40
        # Pravidlo 4: vyváženosť tmavých modulov.
        dark = sum(sum(row) for row in modules)
        total = size * size
        k = (abs(dark * 20 - total * 10) + total - 1) // total - 1
        result += max(0, k) * 10
        return result


def qr_matrix(text: str) -> list[list[bool]]:
    """QR matica (True = tmavý modul) bez tichého okraja."""
    data = text.encode("utf-8")
    for version in range(1, _MAX_VERSION + 1):
        length_bits = 8 if version <= 9 else 16
        if 4 + length_bits + len(data) * 8 <= _data_codewords(version) * 8:
            break
    else:
        raise ValueError("Text je na QR kód príliš dlhý.")
    codewords = _encode_data(data, version)
    best = None
    for mask in range(8):
        qr = _Qr(version, mask)
        qr.draw_function_patterns()
        qr.place_data(codewords)
        score = qr.penalty()
        if best is None or score < best[0]:
            best = (score, qr.modules)
    return best[1]


def qr_svg(text: str, border: int = 4) -> str:
    """QR kód ako SVG (biele pozadie, čierne moduly)."""
    matrix = qr_matrix(text)
    size = len(matrix)
    total = size + border * 2
    parts = []
    for y, row in enumerate(matrix):
        x = 0
        while x < size:
            if row[x]:
                start = x
                while x < size and row[x]:
                    x += 1
                parts.append(f"M{start + border} {y + border}"
                             f"h{x - start}v1h{start - x}z")
            else:
                x += 1
    path = "".join(parts)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" '
            f'viewBox="0 0 {total} {total}" role="img" '
            f'aria-label="QR kód">'
            f'<rect width="{total}" height="{total}" fill="#ffffff"/>'
            f'<path d="{path}" fill="#000000"/></svg>')
