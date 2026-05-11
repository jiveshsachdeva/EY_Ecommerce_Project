import sqlite3 as sq
import pandas as pd
import os

# ── Paths ────────────────────────────────────────────
csv_folder = "../data"          # Folder with CSV files
db_path    = "../database.db"   # Output database file

# ── CSV File Names ───────────────────────────────────
csv_files = [
    "Customer",
    "Date",
    "Delivery",
    "Inventory",
    "Marketing",
    "Product",
    "Sales"
]

# ── Connect to SQLite Database ───────────────────────
db   = sq.connect(db_path)
cursor = db.cursor()
print(f"✅ Database created at: {os.path.abspath(db_path)}")

# ── Load Each CSV into Database ──────────────────────
for name in csv_files:
    file_path = os.path.join(csv_folder, f"{name}.csv")
    if os.path.exists(file_path):
        df = pd.read_csv(file_path)
        df.to_sql(name, db, if_exists="replace", index=False)
        print(f"✅ Loaded: {name} ({len(df)} rows, {len(df.columns)} columns)")
    else:
        print(f"❌ File not found: {file_path}")

# ── Verify Tables in Database ────────────────────────
cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
tables = cursor.fetchall()
print("\n📦 Tables in Database:")
for table in tables:
    print(f"   - {table[0]}")

# ── Close Connection ─────────────────────────────────
db.close()
print("\n🎉 All done! Database is ready.")