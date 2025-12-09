# monte_carlo.py
import pandas as pd
import numpy as np

def load_data(path="jumlah_wisatawan_mancanegara_domestik_datang_ke_kota_bandung.csv"):
    # asumsi kolom sesuai CSV:
    # id,kode_provinsi,nama_provinsi,bps_kode_kabupaten_kota,bps_nama_kabupaten_kota,
    # jenis_wisatawan,jumlah_wisatawan,satuan,tahun
    df = pd.read_csv(path)
    # filter untuk Kota Bandung jika dataset berisi banyak kab/kota
    if 'bps_nama_kabupaten_kota' in df.columns:
        df = df[df['bps_nama_kabupaten_kota'].str.contains('BANDUNG', case=False)]
    # Agregasi per tahun (gabung domestik + mancanegara)
    yearly = df.groupby('tahun')['jumlah_wisatawan'].sum().sort_index()
    return yearly.astype(float)

def compute_log_returns(series):
    # gunakan perubahan log untuk stabilitas
    s = series.values
    returns = np.diff(np.log(s))
    return returns

def monte_carlo_forecast(series, years_ahead=5, n_sim=10000, seed=42):
    np.random.seed(seed)
    returns = compute_log_returns(series)
    mu = returns.mean()
    sigma = returns.std(ddof=1)
    last = series.iloc[-1]
    sims = np.zeros((n_sim, years_ahead))
    for i in range(n_sim):
        shocks = np.random.normal(mu, sigma, years_ahead)
        path = last * np.exp(np.cumsum(shocks))
        sims[i, :] = path
    # build dataframe of results per year
    years = [int(series.index[-1] + i + 1) for i in range(years_ahead)]
    df = pd.DataFrame(sims, columns=years)
    summary = df.apply(lambda col: {
        'mean': col.mean(),
        'median': col.median(),
        'p05': col.quantile(0.05),
        'p95': col.quantile(0.95)
    }).T
    summary = pd.DataFrame(summary.tolist(), index=summary.index)
    return df, summary

if __name__ == "__main__":
    series = load_data()
    sims, summary = monte_carlo_forecast(series, years_ahead=5, n_sim=5000)
    print("Ringkasan prediksi (per tahun):")
    print(summary)
    sims.to_csv("simulations.csv", index=False)
