import sqlite3

conn = sqlite3.connect("database/pbo_mis.db")
cur = conn.cursor()

print("=" * 60)
print("TABLES")
print("=" * 60)

cur.execute("SELECT name FROM sqlite_master WHERE type='table'")
for table in cur.fetchall():
    print(table[0])

print("\n" + "=" * 60)
print("QUALIFICATIONS SCHEMA")
print("=" * 60)

cur.execute("PRAGMA table_info(qualifications)")
columns = cur.fetchall()

if not columns:
    print("Table 'qualifications' does not exist.")
else:
    for column in columns:
        print(column)

conn.close()