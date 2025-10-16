import wfdb
import matplotlib.pyplot as plt
import neurokit2 as nk

# Load sample ECG signal from PhysioNet (record 100 from MIT-BIH dataset)
record = wfdb.rdrecord('100', sampfrom=0, sampto=10000, pn_dir='mitdb')

# Extract ECG signal (Channel 0)
ecg_signal = record.p_signal[:, 0]

# Clean ECG signal
ecg_cleaned = nk.ecg_clean(ecg_signal, sampling_rate=360)

# Process ECG to extract peaks and HRV features
signals, info = nk.ecg_process(ecg_cleaned, sampling_rate=360)

# Plot ECG signal with R-peaks
nk.ecg_plot(signals)
plt.show()

# Calculate time-domain HRV metrics
hrv_metrics = nk.hrv_time(signals, sampling_rate=360)

print("\n🧠 HRV Metrics:")
print(hrv_metrics)
