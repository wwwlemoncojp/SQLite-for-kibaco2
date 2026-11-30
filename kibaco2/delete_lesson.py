import sqlite3

dbname = 'kibaco2.sqlite3'
conn = sqlite3.connect(dbname)
cur = conn.cursor()

while True:

    choice = input("\n削除したい授業のIDを入力してください>>").strip()

    select_sql = 'SELECT * FROM lesson where ID = ?'
    cur.execute(select_sql, (choice,))
    rows = cur.fetchall()
    if rows:
        for row in rows:
            print(row)
        break
    choice = input("\nこの内容を削除しますか？[Y/n]>>")
    if choice == "Y":
        # 削除を追加


conn.commit()
conn.close()