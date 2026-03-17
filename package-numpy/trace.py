import numpy as np

# Trace hanya bisa di hitung jika matriks itu berbentuk persegi

matriks = np.array([(1, 5, 3), (2, 9, 0), (6, 4, 1)])

trace = np.trace(matriks)

print(matriks, f"\n Trace dari matriks di atas adalah : {trace}")
