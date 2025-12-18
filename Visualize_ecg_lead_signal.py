# -*- coding: utf-8 -*-
"""
Created on Thu Dec 18 14:33:38 2025

@author: barbate
"""

import wfdb
import os
import matplotlib.pyplot as plt

#Set directory to save data 
data_dir = './mitbih_data'
os.makedirs(data_dir, exist_ok=True)

#Read record 100
record = wfdb.rdrecord(os.path.join(data_dir, '100'))
annotation = wfdb.rdann(os.path.join(data_dir, '100'), 'atr')

#Access signal

signals = record.p_signal

fs= record.fs

print(signals)
print(signals.shape)
print(signals.dtype)

print(annotation.sample[:10])
print(annotation.symbol[:10])

ecg_lead1 = signals[:,0]

#Plot first 5 seconds
plt.figure(figsize=(12,4))
plt.plot(ecg_lead1[:1*fs])
plt.title("ECG Lead 1 (first 5 seconds)")
plt.xlabel("Samples")
plt.ylabel("mV")
plt.show()

