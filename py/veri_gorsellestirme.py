#!/usr/bin/env python
# coding: utf-8

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Veri setini oku
data = pd.read_csv('../data/50_Startups.csv')

# 1. Görev: R&D Harcaması ile Kâr Arasındaki İlişki
plt.figure(figsize=(8,5))
plt.scatter(data['R&D Spend'], data['Profit'], color='blue', alpha=0.6)
plt.title('R&D Harcaması ile Kâr Arasındaki İlişki', fontsize=13)
plt.xlabel('R&D Harcaması')
plt.ylabel('Kâr')
plt.grid(True, linestyle='--', alpha=0.5)
plt.savefig('../images/rd_vs_profit.png')
plt.show()

# 2. Görev: Yönetim Harcaması ile Kâr Arasındaki İlişki
plt.figure(figsize=(8,5))
plt.scatter(data['Administration'], data['Profit'], color='green', alpha=0.6)
plt.title('Yönetim Harcaması ile Kâr Arasındaki İlişki', fontsize=13)
plt.xlabel('Yönetim Harcaması')
plt.ylabel('Kâr')
plt.grid(True, linestyle='--', alpha=0.5)
plt.savefig('../images/admin_vs_profit.png')
plt.show()

# 3. Görev: Eyaletlere Göre Ortalama Kâr
plt.figure(figsize=(8,5))
state_profit = data.groupby('State')['Profit'].mean()
state_profit.plot(kind='bar', color=['#1f77b4','#ff7f0e','#2ca02c'])
plt.title('Eyaletlere Göre Ortalama Kâr', fontsize=13)
plt.xlabel('Eyalet')
plt.ylabel('Ortalama Kâr')
plt.grid(axis='y', linestyle='--', alpha=0.6)
plt.savefig('../images/state_avg_profit.png')
plt.show()

# 4. Görev: Harcama Türlerinin Karşılaştırması (Boxplot)
plt.figure(figsize=(8,5))
plt.boxplot(
    [data['R&D Spend'], data['Administration'], data['Marketing Spend']],
    labels=['R&D', 'Yönetim', 'Pazarlama'],
    patch_artist=True
)
plt.title('Harcama Türlerinin Karşılaştırması (Boxplot)', fontsize=13)
plt.ylabel('Harcama Tutarı')
plt.grid(True, linestyle='--', alpha=0.5)
plt.savefig('../images/harcama_boxplot.png')
plt.show()
