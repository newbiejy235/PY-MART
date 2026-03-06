import time
header = "*WELCOME TO PY-MART*"

print("="*len(header))
print(header)
print("="*len(header))



prices = {
    "sawi": 5000,
    "Apel": 10000,
    "Burger": 10000,
    "Soda": 5000,
    "Kelapa": 15000
}

def jumlah(barang):
    # qty = jumlah barang
    qty = int(input(f"Berapa banyak {barang} yang ingin dibeli? : "))
    keranjang.append({
        "nama": barang,
        "qty": qty,
        "harga_satuan": prices[barang],
        "total_item": prices[barang] * qty
    })
    print(f"Berhasil menambahkan {qty} {barang} ke keranjang.")



keranjang = []
while True:
    print("\n")
    Pilihan = input("Ingin berbelanja? [y/n] | [cart] | [remove] | [bayar]: ")
    
    if(Pilihan == 'n'):
        print("Terimakasih sudah datang ke PY-MART, datang kembali..")
        break
    elif(Pilihan == 'y'):
        print("Loading... \n\n\n")
        time.sleep(2)
        inputUser = input("""
        Silahkan pilih kategori yang tersedia di toko kami :)
        
        Sawi    (5.000)     [1]
        Apel    (10.000)    [2]
        Burger  (10.000)    [3]
        Soda    (5.000)     [4]
        Kelapa  (15.000)    [5]
        

        Pilih  barang yang ingin dibeli :
        """)
        
        match inputUser:
            case "1": 
                (jumlah("sawi"))
            case "2": 
                (jumlah("Apel"))
            case "3": 
                (jumlah("Burger"))
            case "4": 
                (jumlah("Soda"))
            case "5": 
                (jumlah("Kelapa"))
    
    elif(Pilihan == "cart"):
        print("\n")
        print("PY-CART")
        print("="*25)
        
        for i in range(len(keranjang)):
            print(f'{i+1}. {keranjang[i]}')
        if(len(keranjang) <= 0):
            print("Kamu belum order apapun")
        print("="*25)
        
        
    elif(Pilihan == "remove"):
        print('Ketik sesuai dengan nama barang dan jumlahnya')
        hapus = input("pilih barang yang ingin dihapus: ")
        if(hapus in keranjang):
            keranjang = [item for item in keranjang if item !=hapus]
            print("Sukses hapus barang dari keranjang")
        
        else:
         print("Barang tidak ditemukan \n")

    
    
    # AI
    elif(Pilihan == "bayar"):
        if not keranjang:
            print("Keranjang kosong, belanja dulu yuk!")
            continue
        
        total_bayar = sum(item['total_item'] for item in keranjang)
        
        print("\n" + "="*30)
        print("RINGKASAN PEMBAYARAN")
        for item in keranjang:
            print(f"{item['nama']} x{item['qty']} : Rp{item['total_item']:,}")
        print("-" * 30)
        print(f"TOTAL YANG HARUS DIBAYAR: Rp{total_bayar:,}")
        print("="*30)
        
        bayar = int(input("Masukkan nominal uang: "))
        if bayar >= total_bayar:
            kembalian = bayar - total_bayar
            print(f"Pembayaran Berhasil! Kembalian Anda: Rp{kembalian:,}")
            keranjang.clear() # Kosongkan keranjang setelah bayar
        else:
            print(f"Uang tidak cukup! Kurang Rp{total_bayar - bayar:,}")
         
        
        
    
    else:
        print('input tidak valid, pilih input yang tersedia!! \n')
        