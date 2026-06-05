import pandas as pd

df = pd.read_excel('siparisler.xlsx', sheet_name='Input Data')
df['MOQ'] = pd.to_numeric(df['MOQ'], errors='coerce').fillna(0).astype(int)
df['Amount'] = pd.to_numeric(df['Amount'], errors='coerce').fillna(0).astype(int)

output_data = []
mevcut_id, toplam_miktar, ilk_tarih, moq_degeri = None, 0, None, 0

for _, row in df.iterrows():
    row_id, tarih, moq, miktar = str(row['ID']).strip(), row['Date'], row['MOQ'], row['Amount']

    if moq <= 0 or miktar <= 0: continue

    if mevcut_id != row_id:
        if toplam_miktar > 0:
            output_data.append({'ID': mevcut_id, 'Date': ilk_tarih, 'MOQ': moq_degeri, 'New Amount': toplam_miktar})
        mevcut_id, toplam_miktar, ilk_tarih, moq_degeri = row_id, 0, tarih, moq

    while toplam_miktar >= moq_degeri:
        output_data.append({'ID': mevcut_id, 'Date': ilk_tarih, 'MOQ': moq_degeri, 'New Amount': moq_degeri})
        toplam_miktar -= moq_degeri
        if toplam_miktar == 0: ilk_tarih = tarih

    if toplam_miktar == 0: ilk_tarih = tarih
    toplam_miktar += miktar

if toplam_miktar > 0:
    output_data.append({'ID': mevcut_id, 'Date': ilk_tarih, 'MOQ': moq_degeri, 'New Amount': toplam_miktar})


sonuc_df = pd.DataFrame(output_data)
sonuc_df['Date'] = pd.to_datetime(sonuc_df['Date'], dayfirst=True, errors='coerce')
sonuc_df = sonuc_df.sort_values(by=['ID', 'Date'])
sonuc_df['Date'] = sonuc_df['Date'].apply(lambda x: f"{x.day}.{x.month:02d}.{x.year}" if pd.notnull(x) else "")

sonuc_df[['ID', 'Date', 'MOQ', 'New Amount']].to_excel('Output_Data.xlsx', index=False)
sonuc_df[['ID', 'Date', 'MOQ', 'New Amount']].to_csv('Output_Data.csv', index=False)

print(f" Veri tam {len(sonuc_df)} satıra düşürüldü ve sıralandı.")