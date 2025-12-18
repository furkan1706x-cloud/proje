import socket
import binascii

def hesapla_checksum(veri, yontem):
    byte_verisi = veri.encode('utf-8')
    if yontem == "PARITY":
        toplam_birler = sum(bin(byte).count('1') for byte in byte_verisi)
        return "1" if toplam_birler % 2 != 0 else "0"
    elif yontem == "CRC16":
        crc = binascii.crc_hqx(byte_verisi, 0)
        return format(crc, '04X')
    elif yontem == "CHECKSUM":
        return format(sum(byte_verisi) % 256, '02X')
    return "0000"

def istemci1_baslat():
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.connect(('127.0.0.1', 12347))
            
            veri = input("1. Metni girin: ")
            print("2. Yöntem Seçin: [1] Parity, [2] CRC-16, [3] Checksum")
            secim = input("Seçim (1-3): ")
            
            yontem = "CRC16"
            if secim == '1': yontem = "PARITY"
            elif secim == '3': yontem = "CHECKSUM"
            
            kod = hesapla_checksum(veri, yontem)
            paket = f"{veri}|{yontem}|{kod}"
            
            s.sendall(paket.encode('utf-8'))
            print(f"Gönderildi: {paket}")
            
    except ConnectionRefusedError:
        print("Sunucu kapalı.")

if __name__ == "__main__":
    istemci1_baslat()