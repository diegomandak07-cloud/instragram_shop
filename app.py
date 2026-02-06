from flask import Flask, redirect, render_template, url_for
info_toko = {
    "nama": "Level Up Store",
    "slogan": "Satu Toko, Semua Game",
    "lokasi": "Sangihe",
    "no_wa" : "62857914479292"
}

daftar_produk = [
    {
        "id": 1, # 
        "nama": "Voucher Game",
        "harga": 110000,
        "gambar": "Voucher Game.jpg"
    },{
        "id": 2, # 
        "nama": "GTA 5",
        "harga": 450000,
        "gambar": "Gta 5.jpg"
    },{
        "id": 3, # 
        "nama": "Secretlab",
        "harga": 9000000,
        "gambar": "Secretlab.jpg"
    }]

keranjang_biru = [
]

app = Flask(__name__)
# membuat Rute (jalan)
@app.route('/')
def home():
    total_item = sum(item['jumlah'] for item in keranjang_biru)
    
    return render_template(
        'index.html', 
        data=info_toko, 
        produk=daftar_produk, 
        total_item=total_item  # Kirim variabel ini ke HTML
    )


@app.route('/add/<int:id_barang>')
def add_to_cart(id_barang):
    item_di_keranjang = next((item for item in keranjang_biru if item['id'] == id_barang), None)

    if item_di_keranjang:
        item_di_keranjang['jumlah'] += 1
    else:
        produk_pilihan = next((p for p in daftar_produk if p['id'] == id_barang), None)
        if produk_pilihan:
            item_baru = produk_pilihan.copy()
            item_baru['jumlah'] = 1
            keranjang_biru.append(item_baru)

    return redirect(url_for('home'))


@app.route('/detail/<int:id_barang>')
def halaman_detail(id_barang):
    print("id_barang:", id_barang)
    barang_ketemu = None

    for p in daftar_produk:
        if p['id'] == id_barang:
            barang_ketemu = p
            break

    if barang_ketemu is None:
        return "Barang tidak ditemukan", 404
    
    
    total_item = sum(item['jumlah'] for item in keranjang_biru)

    return render_template(
        'detail.html',
        barang=barang_ketemu,
        data_toko=info_toko,
        total_item=total_item
    )
    

@app.route('/keranjang')
def list_item():
    total_harga = sum(item['harga'] * item['jumlah'] for item in keranjang_biru)
    return render_template('keranjang.html', produk=keranjang_biru, total_harga=total_harga, data_toko=info_toko)

@app.route('/checkout_proses')
def checkout_proses():
    # Mengosongkan list keranjang
    keranjang_biru.clear()
    # Mengembalikan teks "success" agar JavaScript tahu proses selesai
    return "success"

@app.route('/tambah/<int:id_barang>')
def tambah_jumlah(id_barang):
    for p in keranjang_biru:
        if p['id'] == id_barang:
            p['jumlah'] += 1
            break
    return redirect(url_for('list_item'))

@app.route('/kurang/<int:id_barang>')
def kurang_jumlah(id_barang):
    for p in keranjang_biru:
        if p['id'] == id_barang:
            if p['jumlah'] > 1:
                p['jumlah'] -= 1
            else:
                # Opsional: Hapus dari keranjang jika jumlahnya 0
                keranjang_biru.remove(p)
            break
    return redirect(url_for('list_item'))

if __name__ == '__main__' :
    app.run(debug=True)
