import serial
import time
import math

# Seri port ve baud
ser = serial.Serial('COM6', 115200, timeout=5)

# Firmware dosyası
with open('jump_to_app2.bin', 'rb') as f:
    fw_data = f.read()

fw_size = len(fw_data)
print(f"Firmware boyutu: {fw_size} bayt")

# 4 byte alignment için padding ekle
padding = (4 - (fw_size % 4)) % 4
if padding:
    fw_data += b'\xFF' * padding
    print(f"Padding eklendi: {padding} bayt")

# Basit header: 4 byte fw_size, 4 byte CRC (şimdilik 0)
ser.write(fw_size.to_bytes(4, 'little'))
ser.write(b'\x00\x00\x00\x00')  # CRC placeholder

time.sleep(0.05)  # bootloader hazır olsun

# Chunk ile gönderim
CHUNK_SIZE = 256  # veya 1024
total_chunks = math.ceil(len(fw_data) / CHUNK_SIZE)
print(f"Toplam chunk: {total_chunks}")

for i in range(0, len(fw_data), CHUNK_SIZE):
    chunk = fw_data[i:i+CHUNK_SIZE]
    ser.write(chunk)
    time.sleep(0.01)  # STM32 buffer overflow önlemek için

ser.close()
print("Firmware gönderimi tamamlandı!")
