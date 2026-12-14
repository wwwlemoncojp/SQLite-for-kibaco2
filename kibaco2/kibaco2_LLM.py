from google import genai
import sqlite3

client = genai.Client()

dbname = 'kibaco2.sqlite3'
conn = sqlite3.connect(dbname)
cur = conn.cursor()

while(True):

    question = input("\nプロンプトを入力>>").strip()

    if(question == "end"):
        break

    cur.execute(
        "SELECT sql FROM sqlite_master WHERE type = 'table' AND sql IS NOT NULL;" 
    )
    schema = "\n".join(row[0] for row in cur.fetchall())

    sql_prompt = f"""
    以下のSQLiteテーブル定義に基づき、質問に答えるSQL文を1つだけ出力してください。
    解説やマークダウン記法は含めず、SQL文のみを返してください。


    【テーブル定義】
    {schema}

    【質問】
    {question}
    """

    sql_resp = client.models.generate_content(
        model = "gemini-3.5-flash-lite",
        contents = sql_prompt,
    )

    print(sql_resp.text)

    cur.execute(sql_resp.text)

    print(cur.fetchall())


cur.close()
conn.close()