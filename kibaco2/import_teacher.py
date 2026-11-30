import sqlite3

dbname = 'kibaco2.sqlite3'
conn = sqlite3.connect(dbname)
cur = conn.cursor()

ID = input("IDを入力 (ex: 27)>> ")
name = input("氏名を入力 (ex: 田中　太郎)>> ")

cur.execute('INSERT INTO teacher (ID, name) VALUES (?, ?)', (ID, name))

conn.commit()
conn.close()