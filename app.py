"""Website Sistem Penjualan dan Stok UMKM Risol. Jalankan: python app.py"""
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
from urllib.parse import urlparse
from datetime import datetime
import json, uuid

BASE = Path(__file__).resolve().parent
DATA_FILE = BASE / 'data_risol.json'
HOST, PORT = '127.0.0.1', 8000
DATA_AWAL = [
    {"nama":"Risol Sayur","harga":4000,"stok":25}, {"nama":"Coklat Lumer","harga":5000,"stok":18},
    {"nama":"Matcha Lumer","harga":5000,"stok":12}, {"nama":"Tuna Jagung","harga":5000,"stok":15},
    {"nama":"Pizza","harga":5000,"stok":15}, {"nama":"Mayo Sosis","harga":6000,"stok":18},
    {"nama":"Coklat Keju","harga":6000,"stok":15}, {"nama":"Oreo","harga":7000,"stok":14},
    {"nama":"Oreo Tiramisu","harga":7000,"stok":12}, {"nama":"Abon Sapi","harga":7000,"stok":12},
    {"nama":"Taro","harga":7000,"stok":15}, {"nama":"Red Velvet","harga":7000,"stok":15}
]

def load_data():
    if not DATA_FILE.exists():
        data = {"produk": [dict(p, id=str(uuid.uuid4())) for p in DATA_AWAL], "transaksi": []}
        save_data(data); return data
    try:
        data = json.loads(DATA_FILE.read_text(encoding='utf-8'))
        data.setdefault('produk', []); data.setdefault('transaksi', [])
        for p in data['produk']: p.setdefault('id', str(uuid.uuid4()))
        return data
    except (json.JSONDecodeError, OSError):
        raise RuntimeError('File data_risol.json rusak atau tidak dapat dibaca. Periksa/cadangkan file tersebut.')

def save_data(data):
    temp = DATA_FILE.with_suffix('.tmp')
    temp.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding='utf-8')
    temp.replace(DATA_FILE)

def rupiah(n): return 'Rp' + f'{int(n):,}'.replace(',', '.')

class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs): super().__init__(*args, directory=str(BASE), **kwargs)
    def log_message(self, fmt, *args): print('[%s] %s' % (self.log_date_time_string(), fmt % args))
    def send_json(self, obj, status=200):
        raw=json.dumps(obj, ensure_ascii=False).encode(); self.send_response(status); self.send_header('Content-Type','application/json; charset=utf-8'); self.send_header('Content-Length',str(len(raw))); self.send_header('Cache-Control','no-store'); self.end_headers(); self.wfile.write(raw)
    def body(self):
        n=int(self.headers.get('Content-Length',0));
        if n > 1_000_000: raise ValueError('Data terlalu besar.')
        return json.loads(self.rfile.read(n) or b'{}')
    def do_GET(self):
        path=urlparse(self.path).path
        if path == '/api/data':
            try: self.send_json(load_data())
            except Exception as e: self.send_json({'error':str(e)},500)
        elif path == '/': self.path='/static/index.html'; super().do_GET()
        else: super().do_GET()
    def do_POST(self):
        path=urlparse(self.path).path
        try:
            d=load_data(); b=self.body()
            if path == '/api/products':
                nama=str(b.get('nama','')).strip(); harga=int(b.get('harga',0)); stok=int(b.get('stok',-1))
                if not nama or harga<=0 or stok<0: raise ValueError('Nama wajib diisi, harga harus lebih dari 0, dan stok tidak boleh negatif.')
                if any(p['nama'].casefold()==nama.casefold() for p in d['produk']): raise ValueError('Nama produk sudah terdaftar.')
                p={'id':str(uuid.uuid4()),'nama':nama,'harga':harga,'stok':stok}; d['produk'].append(p); save_data(d); self.send_json(p,201)
            elif path.startswith('/api/products/'):
                pid=path.rsplit('/',1)[-1]; p=next((x for x in d['produk'] if x['id']==pid),None)
                if not p: raise LookupError('Produk tidak ditemukan.')
                if b.get('action')=='delete': d['produk'].remove(p); save_data(d); self.send_json({'message':'Produk dihapus.'}); return
                nama=str(b.get('nama',p['nama'])).strip(); harga=int(b.get('harga',p['harga'])); stok=int(b.get('stok',p['stok']))
                if not nama or harga<=0 or stok<0: raise ValueError('Periksa kembali nama, harga, dan stok.')
                if any(x['id']!=pid and x['nama'].casefold()==nama.casefold() for x in d['produk']): raise ValueError('Nama produk sudah digunakan.')
                p.update(nama=nama,harga=harga,stok=stok); save_data(d); self.send_json(p)
            elif path == '/api/stock':
                p=next((x for x in d['produk'] if x['id']==b.get('id')),None); jumlah=int(b.get('jumlah',0))
                if not p: raise LookupError('Produk tidak ditemukan.')
                if jumlah<=0: raise ValueError('Jumlah stok harus lebih dari 0.')
                p['stok']+=jumlah; save_data(d); self.send_json(p)
            elif path == '/api/transactions':
                items=b.get('items',[]); bayar=int(b.get('bayar',0))
                if not items: raise ValueError('Keranjang masih kosong.')
                cart=[]; total=0
                for it in items:
                    p=next((x for x in d['produk'] if x['id']==it.get('id')),None); qty=int(it.get('jumlah',0))
                    if not p or qty<=0: raise ValueError('Produk atau jumlah pembelian tidak valid.')
                    if qty>p['stok']: raise ValueError(f"Stok {p['nama']} tidak mencukupi. Tersedia {p['stok']} buah.")
                    subtotal=p['harga']*qty; total+=subtotal; cart.append({'id':p['id'],'nama':p['nama'],'harga':p['harga'],'jumlah':qty,'subtotal':subtotal})
                if bayar<total: raise ValueError('Uang pembayaran kurang dari total belanja.')
                for it in cart:
                    p=next(x for x in d['produk'] if x['id']==it['id']); p['stok']-=it['jumlah']
                trx={'id':str(uuid.uuid4()),'tanggal':datetime.now().astimezone().isoformat(timespec='seconds'),'barang':cart,'total':total,'bayar':bayar,'kembalian':bayar-total}
                d['transaksi'].append(trx); save_data(d); self.send_json(trx,201)
            else: self.send_json({'error':'Endpoint tidak ditemukan.'},404)
        except LookupError as e: self.send_json({'error':str(e)},404)
        except (ValueError, TypeError, json.JSONDecodeError) as e: self.send_json({'error':str(e) or 'Data tidak valid.'},400)
        except Exception as e: self.send_json({'error':str(e)},500)

if __name__ == '__main__':
    load_data()
    print('\n===========================================')
    print('  SISTEM PENJUALAN DAN STOK UMKM RISOL')
    print(f'  Buka browser: http://{HOST}:{PORT}')
    print('  Tekan Ctrl+C untuk menghentikan server')
    print('===========================================\n')
    try: ThreadingHTTPServer((HOST,PORT),Handler).serve_forever()
    except KeyboardInterrupt: print('\nServer dihentikan.')
