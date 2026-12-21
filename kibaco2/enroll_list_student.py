import sqlite3
from google import genai

dbname = 'kibaco2.sqlite3'
conn = sqlite3.connect(dbname)
cur = conn.cursor()
client = genai.Client()

while True:

    choice = input("\n参照したい生徒のIDを入力>>").strip()

    cur.execute("select * from enroll where studentID = ? AND (grade != 1 AND grade != 0);", (choice,))

    lessoncount = 0
    dropCount = 0

    for row in cur:
        print(row)
        lessoncount += 1

    cur.execute("select * from enfoll where studentID = ? AND (grade == 1 AND grade == 0);", (choice,))

    for row in cur:
        dropCount += 1

    enroll = ("授業数:", lessoncount)

    cur.execute(
        "SELECT sql FROM sqlite_master WHERE type = 'table' AND sql IS NOT NULL;" 
    )
    progress = "合計の授業数:14以上"

    sql_prompt = f"""
    以下の進級要件に基づき、入力された履修状況で、進級が可能であるかどうかを判定し、足りない場合はあといくつの授業の履修が必要なのかを出力する。
    また、合計の落単数についても出力。
    解説などの内容は不要。
    出力は以下のように行う。
    判定:不可能
    不足数:2


    【進級要件】
    {progress}

    【履修状況】
    {enroll}
    """

    sql_resp = client.models.generate_content(
        model = "gemini-3.5-flash-lite",
        contents = sql_prompt,
    )

    print(sql_resp.text)

conn.commit()
conn.close()

# 0:共通基礎科目
# 1:必修
# 2:コース専門科目
# 3:領域専門科目
# 4:その他
