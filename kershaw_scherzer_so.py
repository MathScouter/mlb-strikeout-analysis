import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

# データセット
kershaw_data = {
    'age': [20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37],
    'so': [100, 185, 212, 248, 229, 232, 239, 301, 172, 202, 155, 189, 62, 144, 137, 137, 24, 84]
}


scherzer_data = {
    'age': [23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41],
    'so': [0, 66, 174, 184, 174, 231, 240, 252, 276, 284, 268, 300, 243, 92, 236, 173, 174, 40, 82]
}

# 累積和の計算
df_k = pd.DataFrame(kershaw_data)
df_k['cum_so'] = df_k['so'].cumsum()

df_s = pd.DataFrame(scherzer_data)
df_s['cum_so'] = df_s['so'].cumsum()

# 可視化
plt.figure(figsize=(10, 6))
# カーショー: 青
plt.plot(df_k['age'], df_k['cum_so'], marker='o', markersize=4, color='#1E90FF', label='Kershaw')
# シャーザー: 赤
plt.plot(df_s['age'], df_s['cum_so'], marker='o', markersize=4, color='#DC143C', label='Scherzer')

# グラフの最小限の整形
plt.title('Cumulative Strikeouts by Age', fontsize=14)
plt.xlabel('Age')
plt.ylabel('Total Strikeouts')
plt.xticks(np.arange(20, 43, 2))
plt.grid(True, linestyle=':', alpha=0.6)
plt.legend()
plt.tight_layout()
plt.show()