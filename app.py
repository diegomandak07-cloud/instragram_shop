from flask import Flask, render_template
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

app = Flask(__name__)
# membuat Rute (jalan)
@app.route('/')
def home():
    # Mengirim paket data 'info_toko' ke 'index.html',
    return render_template('index.html', data=info_toko, produk=daftar_produk)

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

    return render_template(
        'detail.html',
        barang=barang_ketemu,
        data_toko=info_toko
    )
    
if __name__ == '__main__' :
    app.run(debug=True)
