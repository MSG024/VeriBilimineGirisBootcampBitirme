#!/usr/bin/env python
# coding: utf-8

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

# 1. Veri setini yükleme
data = pd.read_csv('dava.csv')

# 2. Kümeleme için uygun özellikleri seçme
# Sayısal değişkenler uygun: Case Duration, Number of Witnesses, Legal Fees, Number of Evidence Items, Severity
X = data[['Case Duration (Days)', 'Number of Witnesses', 'Legal Fees (USD)', 'Number of Evidence Items', 'Severity']]

# 3. Veriyi standardize etme
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# 4. Elbow yöntemi ile optimal küme sayısını belirleme
inertia = []
k_range = range(1, 11)
for k in k_range:
    kmeans = KMeans(n_clusters=k, random_state=42)
    kmeans.fit(X_scaled)
    inertia.append(kmeans.inertia_)

# Elbow grafiği
plt.figure(figsize=(8,5))
plt.plot(k_range, inertia, 'bo-')
plt.xlabel('Küme Sayısı')
plt.ylabel('Inertia')
plt.title('Elbow Yöntemi ile Optimal Küme Sayısı')
plt.show()

# 5. K-Means ile kümeleme (örneğin k=3 diyelim)
optimal_k = 3
kmeans = KMeans(n_clusters=optimal_k, random_state=42)
clusters = kmeans.fit_predict(X_scaled)

# 6. Sonuçları orijinal veri ile birleştirme
data['Cluster'] = clusters

# 7. Kümeleme sonuçlarını görselleştirme
plt.figure(figsize=(8,6))
plt.scatter(data['Case Duration (Days)'], data['Legal Fees (USD)'], c=data['Cluster'], cmap='viridis')
plt.xlabel('Case Duration (Days)')
plt.ylabel('Legal Fees (USD)')
plt.title('K-Means Kümeleme Sonuçları')
plt.show()
