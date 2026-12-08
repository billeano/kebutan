import pandas as pd
import numpy as np

df = pd.DataFrame({
    'Cabang': ['Jakarta', 'Jakarta', 'Jakarta', 'Surabaya', 'Surabaya', 'Bandung', ' '],
    'Kategori': ['Elektronik', 'Elektronik', 'Fashion', 'Elektronik', 'Fashion', 'Fashion', 'Fashion'],
    'Penjualan': [1200, 800, 300, 1500, 400, 700, 1000]
})

print(df)
print('====================================================================')

df = df.replace(r'^\s*$', np.nan, regex=True)
df['Cabang'] = df['Cabang'].fillna('Tidak diketahui')

ringkasan = df.groupby('Cabang').agg(
    total_omset=('Penjualan', 'sum'),
    rata_rata=('Penjualan', 'mean'),
    jumlah_transaksi=('Penjualan', 'count')
).reset_index()

ringkasan_kategori = df.groupby(['Cabang', 'Kategori']).agg(
    total_omset=('Penjualan', 'sum'),
    rata_rata=('Penjualan', 'mean')
).reset_index()

print(ringkasan)
print('====================================================================')
print(ringkasan_kategori)