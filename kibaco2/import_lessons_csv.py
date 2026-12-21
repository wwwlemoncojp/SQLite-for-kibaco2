import sqlite3
import pandas as pd

# pandasでカレントディレクトリにあるcsvファイルを読み込む
# csvには、1列目にID, 2列目にname, 3列目にteacher, 4列目にtypeが入っている。
# 末尾の空欄列は読み込まず、4列だけを使用する。
df = pd.read_csv('lessonList.csv', encoding="cp932", usecols=range(4))

# カラム名（列ラベル）を作成。csv file内にcolumn名がある場合は、下記は不要
# pandasが自動で1行目をカラム名として認識してくれる。
df.columns = ['ID', 'name', 'teacher', 'type']

dbname = 'kibaco2.sqlite3'

conn = sqlite3.connect(dbname)
cur = conn.cursor()

# dbのnameをstudentとし、読み込んだcsvファイルをsqlに書き込む
# if_existsで、もしすでにstudentが存在していたら、書き換えるように指示
df.to_sql('lesson', conn, if_exists='replace')

# 作成したデータベースを1行ずつ見る
select_sql = 'SELECT * FROM lesson'
for row in cur.execute(select_sql):
    print(row)

cur.close()
conn.close()

# 0:共通基礎科目
# 1:必修
# 2:コース専門科目
# 3:領域専門科目
# 4:その他
