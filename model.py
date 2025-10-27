from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
import pickle
import numpy as np

# Contoh data
X = np.array([[1,2],[3,4],[5,6]])
y = np.array([0,1,0])

# Buat dan fit scaler
scaler = StandardScaler()
scaler.fit(X)
pickle.dump(scaler, open('scaler.pkl', 'wb'))

# Buat dan fit model (gunakan data yang sudah di-scaling)
model = RandomForestClassifier()
model.fit(scaler.transform(X), y)
pickle.dump(model, open('model.pkl', 'wb'))

print("scaler.pkl dan model.pkl berhasil dibuat!")
