"""How much does counting immature cohorts understate repeat activity?"""
import random
import sqlite3

QUERY = """
WITH eligible AS (
  SELECT id, joined FROM users WHERE joined + :age <= 15
), active AS (
  SELECT DISTINCT e.id FROM eligible e JOIN sessions s
    ON e.id = s.uid AND s.week = e.joined + :age
)
SELECT (SELECT COUNT(*) FROM active), (SELECT COUNT(*) FROM eligible),
       (SELECT COUNT(*) FROM users)
"""


def run(levels):
    db = sqlite3.connect(':memory:')
    db.executescript('CREATE TABLE users(id PRIMARY KEY, joined); CREATE TABLE sessions(uid, week);')
    rng = random.Random(21)
    for uid in range(6000):
        start = rng.randrange(16)
        db.execute('INSERT INTO users VALUES (?,?)', (uid, start))
        for week in range(start+1, 16):
            if rng.random() < .58*.9**(week-start):
                db.executemany('INSERT INTO sessions VALUES (?,?)', [(uid, week)]*rng.randint(1, 3))
    for age in levels:
        active, eligible, all_users = db.execute(QUERY, {'age': age}).fetchone()
        assert active <= eligible <= all_users
        yield 100*active/eligible, 100*active/all_users, eligible
    db.close()
