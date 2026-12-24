import psycopg2

conn = psycopg2.connect(
    host="localhost",
    port=5432,
    dbname="ecommerce_data_platform",
    user="postgres",
)
cur = conn.cursor()
cur.execute("SELECT version();")
print(cur.fetchone())
cur.close()
conn.close()