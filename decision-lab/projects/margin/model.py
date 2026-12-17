"""Which sales channel loses its margin first as returns rise?"""
import random
import sqlite3

QUERY = """
WITH ledger AS (
  SELECT channel, price,
         CASE WHEN draw < risk + :shock THEN -shipping - 120
              ELSE price * (1-fee) - cost - shipping END AS contribution
  FROM orders
)
SELECT channel, 100.0 * SUM(contribution) / SUM(price)
FROM ledger GROUP BY channel ORDER BY channel
"""


def run(levels):
    rng = random.Random(88)
    db = sqlite3.connect(':memory:')
    db.execute('CREATE TABLE orders(channel, price, cost, shipping, fee, risk, draw)')
    for _ in range(25000):
        channel = rng.randrange(3)
        price = rng.randint(400, 1600)
        db.execute('INSERT INTO orders VALUES (?,?,?,?,?,?,?)',
                   (channel, price, price*rng.uniform(.5, .76), [85, 100, 70][channel],
                    [.03, .18, .13][channel], [.08, .18, .11][channel], rng.random()))
    for shock in levels:
        rows = db.execute(QUERY, {'shock': shock/100}).fetchall()
        assert len(rows) == 3
        yield tuple(margin for _, margin in rows)
    db.close()
