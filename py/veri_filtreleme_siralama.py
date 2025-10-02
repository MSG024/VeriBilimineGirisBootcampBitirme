#!/usr/bin/env python
# coding: utf-8

import pandas as pd

# Veri setini oku
data = pd.read_csv("country.csv")

# 1. Görev: Nüfusa göre azalan sırada ülkeleri listeleme
population_sorted = data.sort_values(by="Population", ascending=False)
print("1. Nüfusa göre azalan sırada ülkeler:")
print(population_sorted[["Country", "Population"]].head(10))  # ilk 10 ülke

# 2. Görev: GDP per capita’ya göre artan sırada ülkeleri listeleme
gdp_sorted = data.sort_values(by="GDP ($ per capita)", ascending=True)
print("\n2. GDP per capita’ya göre artan sırada ülkeler:")
print(gdp_sorted[["Country", "GDP ($ per capita)"]].head(10))

# 3. Görev: Nüfusu 10 milyonun üzerinde olan ülkeleri seçme
population_over_10m = data[data["Population"] > 10000000]
print("\n3. Nüfusu 10 milyonun üzerinde olan ülkeler:")
print(population_over_10m[["Country", "Population"]].head(10))

# 4. Görev: Literacy oranına göre en yüksek ilk 5 ülkeyi seçme
literacy_sorted = data.sort_values(by="Literacy (%)", ascending=False)
top5_literacy = literacy_sorted.head(5)
print("\n4. En yüksek okur-yazarlık oranına sahip ilk 5 ülke:")
print(top5_literacy[["Country", "Literacy (%)"]])

# 5. Görev: GDP per capita > 10.000 olan ülkeleri filtreleme
gdp_over_10000 = data[data["GDP ($ per capita)"] > 10000]
print("\n5. GDP per capita 10.000’den büyük olan ülkeler:")
print(gdp_over_10000[["Country", "GDP ($ per capita)"]].head(10))

# 6. Görev: Nüfus yoğunluğu en yüksek ilk 10 ülkeyi bulma
density_sorted = data.sort_values(by="Pop. Density (per sq. mi.)", ascending=False)
top10_density = density_sorted.head(10)
print("\n6. En yüksek nüfus yoğunluğuna sahip ilk 10 ülke:")
print(top10_density[["Country", "Pop. Density (per sq. mi.)"]])
