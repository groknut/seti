import random, string, time, sys
import pymysql

conn = pymysql.connect(
    host     = "mysql-loadtest",
    user     = "testuser",
    password = "testpass",
    database = "testdb",
    autocommit = False,
)
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS random_data (
    id         INT AUTO_INCREMENT PRIMARY KEY,
    name       VARCHAR(100) NOT NULL,
    email      VARCHAR(150) NOT NULL,
    age        TINYINT UNSIGNED NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
""")

alpha = string.ascii_lowercase + string.digits
rows = [
    (
        "User_" + "".join(random.choices(alpha, k=8)),
        "user_%d@example.com" % random.randint(0, 10**9),
        random.randint(18, 80),
    )
    for _ in range(10000)
]

sql = "INSERT INTO random_data (name, email, age) VALUES (%s, %s, %s)"

start = time.perf_counter()
cur.executemany(sql, rows)   # single round-trip for 10 000 rows
conn.commit()
elapsed = time.perf_counter() - start

cur.execute("SELECT COUNT(*) FROM random_data")
count = cur.fetchone()[0]

print(f"Rows in table: {count}")
print(f"Insert time:   {elapsed:.4f} seconds")

cur.close()
conn.close()

