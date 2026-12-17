"""CLI Python penghitung nilai retur barang dan stok akhir setelah barang kembali."""
import argparse
def retur(jumlah,harga,stok_awal):
    return jumlah*harga,stok_awal+jumlah
def main():
    p=argparse.ArgumentParser(description="Hitung retur barang"); p.add_argument("jumlah",type=int); p.add_argument("harga",type=float); p.add_argument("stok",type=int); a=p.parse_args()
    nilai,stok=retur(a.jumlah,a.harga,a.stok); print(f"Nilai retur: Rp{nilai:,.0f}\nStok setelah retur: {stok}")
if __name__=="__main__": main()
