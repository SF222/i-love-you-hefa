#input
berat_telur=5
harga_per_kg=26000
ongkos_angkot=3500
uang_ibu=200000
total_telur=berat_telur*harga_per_kg
total_ongkos=ongkos_angkot*2
total_pengeluaran=total_telur+total_ongkos
sisa_uang=uang_ibu-total_pengeluaran

#output
print("Uang Ibu                           :",uang_ibu)
print("Total Pengeluaran         :",total_pengeluaran)
print("Sisa Uang Ibu                  :Rp",sisa_uang)