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

def istemci2_baslat():
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.connect(('127.0.0.1', 12347))
            print("Sunucuya bağlanıldı, veri bekleniyor...\n")
            
            paket = s.recv(1024).decode('utf-8')
            try:
                veri, yontem, gelen_kod = paket.split('|')
            except ValueError:
                print("HATA: Paket bozuk!")
                return

            hesaplanan = hesapla_checksum(veri, yontem)
            
            print(f"Alınan Veri  : {veri}")
            print(f"Yöntem       : {yontem}")
            print(f"Gelen Kod    : {gelen_kod}")
            print(f"Hesaplanan   : {hesaplanan}")
            
            if gelen_kod == hesaplanan:
                print("\nSONUÇ: [ VERİLER DOĞRU ]")
            else:
                print("\nSONUÇ: [ !!! VERİ BOZULMUŞ !!! ]")
            
    except ConnectionRefusedError:
        print("Sunucu kapalı.")

if __name__ == "__main__":
    istemci2_baslat()