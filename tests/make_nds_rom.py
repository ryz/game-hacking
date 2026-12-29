"""Build a tiny original Nintendo DS test cartridge (128 KiB .nds). Upper screen: blue, red while A is held; lower
screen: green, white while the stylus touches it. Both processors count frames and write what they see into main
RAM from 02100000 (32-bit words, little-endian):
  +00 frames counted by the ARM9         +04 buttons held (bit 0 on: A B Select Start Right Left Up Down R L)
  +08 every button bit that was ever set +0C frames counted by the ARM7
  +10 EXTKEYIN (0 = pressed: bit 0 X, bit 1 Y, bit 6 stylus down; bit 7 on = lid closed)
  +14 +18 stylus X and Y from the touch controller (12 bits, uncalibrated; the core gives pixel * 16)
  +1C the microphone's sample (12 bits)
While Select is held the ARM9 writes 5A to 1234 of the save chip. ROM offset 10000 holds "NDS!". The header names it
"GAMEDB TEST" with game code NGTE (E: North America; build(country=b"P") Europe, b"J" Japan), the banner "Game
DB Test / Homebrew". No emulator's save list has the code, so melonDS gives it its default chip (8 KiB EEPROM).
No game data. The logo area is empty: it runs in emulators that boot directly, not on a console.
The programs are assembled ARM code; the source stands above the words (arm-none-eabi-as -mcpu=arm946e-s and
-mcpu=arm7tdmi, objcopy -O binary).
  python3 tests/make_nds_rom.py OUT.nds"""
import struct
import sys

ARM9_SOURCE = """
    ldr r0, =0x04000304
    ldr r1, =0x8203
    strh r1, [r0]
    mov r4, #0x04000000
    mov r1, #0x10000
    str r1, [r4]
    ldr r0, =0x04001000
    str r1, [r0]
    ldr r5, =0x02100000
    mov r1, #0
    str r1, [r5]
    str r1, [r5, #8]
    mov r6, #0x05000000
out:
    ldrh r0, [r4, #4]
    tst r0, #1
    bne out
in:
    ldrh r0, [r4, #4]
    tst r0, #1
    beq in
count:
    ldr r0, [r5]
    add r0, r0, #1
    str r0, [r5]
    ldr r1, =0x04000130
    ldrh r0, [r1]
    mvn r0, r0
    mov r0, r0, lsl #22
    mov r0, r0, lsr #22
    str r0, [r5, #4]
    ldr r2, [r5, #8]
    orr r2, r2, r0
    str r2, [r5, #8]
    tst r0, #1
    moveq r1, #0x7C00
    movne r1, #0x001F
    strh r1, [r6]
    ldr r2, [r5, #0x10]
    tst r2, #0x40
    ldr r1, =0x7FFF
    moveq r1, #0x03E0
    add r3, r6, #0x400
    strh r1, [r3]
    tst r0, #4
    beq out
    ldr r7, =0x040001A0
    ldr r1, =0xA040
    strh r1, [r7]
    mov r0, #6
    bl last
    mov r0, #2
    bl more
    mov r0, #0x12
    bl more
    mov r0, #0x34
    bl more
    mov r0, #0x5A
    bl last
    b out
last:
    ldr r1, =0xA000
    b send
more:
    ldr r1, =0xA040
send:
    strh r1, [r7]
    strh r0, [r7, #2]
busy:
    ldrh r1, [r7]
    tst r1, #0x80
    bne busy
    bx lr
    .ltorg
"""
ARM9 = """
    E59F0100 E59F1100 E1C010B0 E3A04301 E3A01801 E5841000 E59F00F0 E5801000 E3A05621 E3A01000 E5851000 E5851008
    E3A06405 E1D400B4 E3100001 1AFFFFFC E1D400B4 E3100001 0AFFFFFC E5950000 E2800001 E5850000 E59F10B4 E1D100B0
    E1E00000 E1A00B00 E1A00B20 E5850004 E5952008 E1822000 E5852008 E3100001 03A01B1F 13A0101F E1C610B0 E5952010
    E3120040 E59F107C 03A01E3E E2863B01 E1C310B0 E3100004 0AFFFFE1 E59F7068 E59F1068 E1C710B0 E3A00006 EB000008
    E3A00002 EB000008 E3A00012 EB000006 E3A00034 EB000004 E3A0005A EB000000 EAFFFFD3 E3A01A0A EA000000 E59F102C
    E1C710B0 E1C700B2 E1D710B0 E3110080 1AFFFFFC E12FFF1E 04000304 00008203 04001000 04000130 00007FFF 040001A0
    0000A040
"""

ARM7_SOURCE = """
    mov r4, #0x04000000
    ldr r5, =0x02100000
    ldr r7, =0x040001C0
    ldr r8, =0x04000136
    mov r1, #0
    str r1, [r5, #0xC]
out:
    ldrh r0, [r4, #4]
    tst r0, #1
    bne out
in:
    ldrh r0, [r4, #4]
    tst r0, #1
    beq in
    ldr r0, [r5, #0xC]
    add r0, r0, #1
    str r0, [r5, #0xC]
    ldrh r0, [r8]
    str r0, [r5, #0x10]
    mov r0, #0xD0
    bl ask
    str r0, [r5, #0x14]
    mov r0, #0x90
    bl ask
    str r0, [r5, #0x18]
    mov r0, #0xE0
    bl ask
    str r0, [r5, #0x1C]
    b out
ask:
    mov r9, lr
    ldr r1, =0x8A01
    bl send
    mov r0, #0
    bl send
    mov r10, r0, lsl #8
    ldr r1, =0x8201
    mov r0, #0
    bl send
    orr r0, r0, r10
    mov r0, r0, lsr #3
    bx r9
send:
    strh r1, [r7]
    strh r0, [r7, #2]
busy:
    ldrh r2, [r7]
    tst r2, #0x80
    bne busy
    ldrh r0, [r7, #2]
    bx lr
    .ltorg
"""
ARM7 = """
    E3A04301 E3A05621 E59F70A8 E59F80A8 E3A01000 E585100C E1D400B4 E3100001 1AFFFFFC E1D400B4 E3100001 0AFFFFFC
    E595000C E2800001 E585000C E1D800B0 E5850010 E3A000D0 EB000007 E5850014 E3A00090 EB000004 E5850018 E3A000E0
    EB000001 E585001C EAFFFFEA E1A0900E E59F1048 EB000008 E3A00000 EB000006 E1A0A400 E59F1038 E3A00000 EB000002
    E180000A E1A001A0 E12FFF19 E1C710B0 E1C700B2 E1D720B0 E3120080 1AFFFFFC E1D700B2 E12FFF1E 040001C0 04000136
    00008A01 00008201
"""


def code(words):
    return b"".join(struct.pack("<I", int(w, 16)) for w in words.split())


def crc16(data):
    crc = 0xFFFF
    for b in data:
        crc ^= b
        for _ in range(8):
            crc = crc >> 1 ^ (0xA001 if crc & 1 else 0)
    return crc


def build(country=b"E"):
    rom = bytearray(0x20000)
    arm9, arm7 = code(ARM9), code(ARM7)
    rom[0x00:0x0B] = b"GAMEDB TEST"
    rom[0x0C:0x12] = b"NGT" + country + b"00"
    rom[0x14] = 0                                                       # 128 KiB
    rom[0x20:0x30] = struct.pack("<4I", 0x8000, 0x02000000, 0x02000000, len(arm9))    # ROM offset, entry, RAM, size
    rom[0x30:0x40] = struct.pack("<4I", 0xC000, 0x02380000, 0x02380000, len(arm7))
    rom[0x68:0x6C] = struct.pack("<I", 0x10200)                         # banner
    rom[0x80:0x88] = struct.pack("<2I", len(rom), 0x4000)               # used size, header size
    rom[0x15E:0x160] = struct.pack("<H", crc16(rom[:0x15E]))
    rom[0x8000:0x8000 + len(arm9)] = arm9
    rom[0xC000:0xC000 + len(arm7)] = arm7
    rom[0x10000:0x10004] = b"NDS!"
    banner = bytearray(0x840)
    banner[0] = 1
    for n in range(6):                                                  # the title in six languages
        title = "Game DB Test\nHomebrew".encode("utf-16-le")
        banner[0x240 + 0x100 * n:0x240 + 0x100 * n + len(title)] = title
    banner[2:4] = struct.pack("<H", crc16(banner[0x20:]))
    rom[0x10200:0x10200 + len(banner)] = banner
    return bytes(rom)


if __name__ == "__main__":
    open(sys.argv[1], "wb").write(build())
