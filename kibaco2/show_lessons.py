import sqlite3

dbname = 'kibaco2.sqlite3'
conn = sqlite3.connect(dbname)
cur = conn.cursor()

while True:

    choice = input("\nすべての授業を閲覧しますか？[Y/n]>>").strip()

    if choice == "Y":
        select_sql = 'SELECT * FROM lesson'
        for row in cur.execute(select_sql):
            print(row)
        break
    elif choice == "e":
        print("未実装です☆")
        break
    else:
        print("再入力してください\n")

conn.commit()
conn.close()