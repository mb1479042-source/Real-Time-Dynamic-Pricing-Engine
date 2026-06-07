import pandas as pd
import sqlite3
from xgboost import XGBRegressor
import pickle

# 1. SQLite டேட்டாபேஸில் இருந்து டேட்டாவை எடுத்தல்
conn = sqlite3.connect('market.db')
df = pd.read_sql_query("SELECT * FROM products", conn)
conn.close()

# 2. Features மற்றும் Target பிரித்தல்
X = df[['base_price', 'competitor_price', 'stock_level', 'demand_score']]
# ஒரு சிம்பிள் ஃபார்முலா மூலம் டார்கெட் விலை
y = df['competitor_price'] * 0.95 + (df['demand_score'] * 100)

# 3. XGBoost மாடல் ட்ரெய்னிங்
model = XGBRegressor()
model.fit(X, y)

# 4. மாடலை சேமித்தல்
with open('pricing_model.pkl', 'wb') as f:
    pickle.dump(model, f)

print("XGBoost மாடல் வெற்றிகரமாக ட்ரெய்ன் செய்யப்பட்டது!")
