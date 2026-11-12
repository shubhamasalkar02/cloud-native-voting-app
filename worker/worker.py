import os
import redis
import psycopg2
import time

r = redis.Redis(
    host=os.getenv("REDIS_HOST", "redis"),
    port=6379,
    decode_responses=True
)

while True:
    try:
        vote = r.blpop("votes", timeout=5)

        if vote:
            conn = psycopg2.connect(
                host=os.getenv("PGHOST", "db"),
                database=os.getenv("PGDATABASE", "postgres"),
                user=os.getenv("PGUSER", "postgres"),
                password=os.getenv("PGPASSWORD", "postgres"),
                port=5432
            )

            cur = conn.cursor()
            cur.execute(
                "INSERT INTO votes (vote) VALUES (%s)",
                (vote[1],)
            )

            conn.commit()
            cur.close()
            conn.close()

    except Exception as e:
        print("Worker Error:", e)
        time.sleep(5)
