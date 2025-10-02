# Gerekli kütüphanelerin yüklenmesi
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix, classification_report
import matplotlib.pyplot as plt

# 1. Veri setinin okunması
data = pd.read_csv("dava_sonuclari.csv")

# 2. Eksik değerlerin kontrol edilmesi
print("Eksik değer sayısı:\n", data.isnull().sum())

# Eksik değer varsa ortalama veya mod ile doldurma örneği
data = data.fillna(data.mode().iloc[0])

# 3. Aykırı değer kontrolü (IQR yöntemi)
numeric_cols = data.select_dtypes(include=[np.number]).columns

for col in numeric_cols:
    Q1 = data[col].quantile(0.25)
    Q3 = data[col].quantile(0.75)
    IQR = Q3 - Q1
    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR
    data = data[(data[col] >= lower) & (data[col] <= upper)]

# 4. Kategorik değişkenlerin dönüştürülmesi
data = pd.get_dummies(data, drop_first=True)

# 5. Bağımsız ve bağımlı değişkenlerin ayrılması
X = data.drop("Outcome", axis=1)
y = data["Outcome"]

# 6. Verinin eğitim (%80) ve test (%20) olarak ayrılması
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 7. Decision Tree modelinin oluşturulması
model = DecisionTreeClassifier(criterion="entropy", random_state=42)
model.fit(X_train, y_train)

# 8. Tahmin ve performans ölçümü
y_pred = model.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)
precision = precision_score(y_test, y_pred, average='weighted', zero_division=0)
recall = recall_score(y_test, y_pred, average='weighted')
f1 = f1_score(y_test, y_pred, average='weighted')

print("\n--- Model Performans Metrikleri ---")
print(f"Doğruluk (Accuracy): {accuracy:.2f}")
print(f"Kesinlik (Precision): {precision:.2f}")
print(f"Duyarlılık (Recall): {recall:.2f}")
print(f"F1 Skoru: {f1:.2f}")

print("\n--- Sınıflandırma Raporu ---")
print(classification_report(y_test, y_pred))

# 9. Karar ağacının görselleştirilmesi
plt.figure(figsize=(16,8))
plot_tree(model, feature_names=X.columns, class_names=True, filled=True, fontsize=8)
plt.title("Karar Ağacı Görselleştirmesi")
plt.show()

# 10. Özellik önemleri
importance = pd.DataFrame({
    "Özellik": X.columns,
    "Önem": model.feature_importances_
}).sort_values(by="Önem", ascending=False)

print("\n--- Özellik Önemleri ---")
print(importance)
