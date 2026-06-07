import sqlite3
import random
import time

# 1. SQLite டேட்டாபேஸ் உருவாக்குதல் (இன்ஸ்டால் செய்ய தேவையில்லை, தானாக உருவாகும்)
conn = sqlite3.connect('market.db')
cursor = conn.cursor()

# 2. டேபிள் உருவாக்குதல்
cursor.execute("""
CREATE TABLE IF NOT EXISTS products (
    product_id INTEGER PRIMARY KEY AUTOINCREMENT,
    product_name TEXT,
    base_price REAL,
    competitor_price REAL,
    stock_level INTEGER,
    demand_score INTEGER
);
""")

# 3. ஆரம்ப பொருட்கள் உள்ளீடு (இல்லையென்றால் மட்டும் சேர்க்கும்)
cursor.execute("SELECT COUNT(*) FROM products")
if cursor.fetchone()[0] == 0:
    cursor.executemany("""
    INSERT INTO products (product_name, base_price, competitor_price, stock_level, demand_score)
    VALUES (?, ?, ?, ?, ?);
    """, [
        ('iPhone 15', 80000, 79500, 50, 7),
        ('Laptop Dell', 60000, 59000, 30, 5),
        ('Airpods Pro', 20000, 21000, 100, 8)
    ])
    conn.commit()

print("டேட்டாபேஸ் தயார்! லைவ் மார்க்கெட் சிமுலேஷன் ஆரம்பமானது... (நிறுத்த Ctrl+C அழுத்தவும்)")

try:
    while True:
        prod_id = random.choice([1, 2, 3])
        new_competitor_price = random.randint(18000, 82000)
        new_demand = random.randint(1, 10)
        
        # விலையை டேட்டாபேஸில் மாற்றுதல்
        cursor.execute("""
            UPDATE products 
            SET competitor_price = ?, demand_score = ? 
            WHERE product_id = ?
        """, (new_competitor_price, new_demand, prod_id))
        
        conn.commit()
        print(f"Product {prod_id} updated: Competitor Price = ₹{new_competitor_price}, Demand = {new_demand}")
        
        time.sleep(3) # ஒவ்வொரு 3 வினாடிக்கும் மாறும்
except KeyboardInterrupt:
    conn.close()
