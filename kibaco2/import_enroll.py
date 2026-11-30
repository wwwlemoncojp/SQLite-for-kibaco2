import sqlite3

dbname = 'kibaco2.sqlite3'
conn = sqlite3.connect(dbname)
cur = conn.cursor()

studentID = input("生徒IDを入力 (ex: E00001)>> ")
lessonID = input("授業IDを入力 (ex: L0001)>> ")
year = input("年度を入力 (ex: 2024)>> ")
grade = input("学年を入力 (ex: 4)>> ")

cur.execute('INSERT INTO enroll (studentID, lessonID, year, grade) VALUES (?, ?, ?, ?)', (studentID, lessonID, year, grade))

conn.commit()
conn.close()