import socket
import random

def bit_tersle(karakter):
    val = ord(karakter)
    bit = random.randint(0, 7)
    return chr(val ^ (1 << bit))

def hata_uygula_manuel(veri_paketi):
    try:
        ham_veri, yontem, checksum = veri_paketi.split('|')
    except ValueError:
        return veri_paketi

    print(f"\n--- GELEN VERİ: {ham_veri} ---")
    print("Pakete ne yapılsın?")
    print(" [0] BOZMA (Aynen İlet)")
    print(" [1] Karakter Değiştir (Örn: A -> X)")
    print(" [2] Karakter Sil      (Örn: AB -> A)")
    print(" [3] Karakter Ekle     (Örn: A -> A?)")
    print(" [4] Yer Değiştir      (Örn: AB -> BA)")
    print(" [5] Bit Tersle        (0 -> 1)")
    
    secim = input("Seçiminiz (0-5): ")
    
    veri_list = list(ham_veri)
    uzunluk = len(veri_list)
    
    if secim == '0':
        print(">> Veri temiz iletiliyor.")
        return veri_paketi

    if uzunluk > 0:
        idx = random.randint(0, uzunluk - 1)
        
        if secim == '1': # Değiştir
            veri_list[idx] = 'X'
        elif secim == '2': # Sil
            del veri_list[idx]
        elif secim == '3': # Ekle
            veri_list.insert(idx, '?')
        elif secim == '4' and uzunluk > 1: # Swap
            if idx < uzunluk - 1:
                veri_list[idx], veri_list[idx+1] = veri_list[idx+1], veri_list[idx]
            else: # Sonday ise bir öncekini değiştir
                 veri_list[idx], veri_list[idx-1] = veri_list[idx-1], veri_list[idx]
        elif secim == '5': # Bit
            veri_list[idx] = bit_tersle(veri_list[idx])

    bozuk_veri = "".join(veri_list)
    print(f">> İletilen (Bozuk): {bozuk_veri}")
    return f"{bozuk_veri}|{yontem}|{checksum}"

def sunucu_baslat():
    host = '127.0.0.1'
    port = 12347
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((host, port))
        s.listen()
        print(f"Sunucu {port} portunda. İstemci 2 bekleniyor...")
        
        conn2, _ = s.accept()
        print("İstemci 2 bağlandı. İstemci 1 bekleniyor...")
        
        conn1, _ = s.accept()
        print("İstemci 1 bağlandı.")

        while True:
            data = conn1.recv(1024).decode('utf-8')
            if not data: break
            
            # Burada manuel seçim fonksiyonunu çağırıyoruz
            bozuk_paket = hata_uygula_manuel(data)
            
            conn2.sendall(bozuk_paket.encode('utf-8'))
            break 
            
        conn1.close()
        conn2.close()

if __name__ == "__main__":
    sunucu_baslat()