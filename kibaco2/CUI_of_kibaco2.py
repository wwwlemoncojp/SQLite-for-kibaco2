import subprocess

while True:

    print("Kibaco2へようこそ\n")
    print("作業を選択\n1:データをCSVから入力\n2:データを手打ちで入力\n3:データを閲覧\n0:終了")
    choice = input("\n番号を入力>>").strip()

    if choice == "1":
        print("何を入力する？\n")
        print("1:授業\n2:履修\n3:学生\n4:教員\n")
        choice = input("\n番号を入力>>").strip()
        if choice == "1":
            print("授業をCSVから入力します")
            command = ["python", "import_lessons_csv.py", " "]
            proc = subprocess.Popen(command)
            result = proc.communicate()

            print("完了しました\n")
        elif choice == "2":
            print("履修をCSVから入力します")
            command = ["python", "import_enroll_csv.py", " "]
            proc = subprocess.Popen(command)
            result = proc.communicate()
            
            print("完了しました\n")
        elif choice == "3":
            print("学生をCSVから入力します")
            command = ["python", "import_students_csv.py", " "]
            proc = subprocess.Popen(command)
            result = proc.communicate()
            
            print("完了しました\n")
        elif choice == "4":
            print("教員をCSVから入力します")
            command = ["python", "import_teachers_csv.py", " "]
            proc = subprocess.Popen(command)
            result = proc.communicate()
            
            print("完了しました")
        else:
            print("まだ他にできることはありません;;")
    if choice == "2":
        print("何を入力する？\n")
        print("1:授業\n2:履修\n3:学生\n4:教員\n")
        choice = input("\n番号を入力>>").strip()
        if choice == "1":
            print("授業を手打ちで入力します")
            command = ["python", "import_lesson.py", " "]
            proc = subprocess.Popen(command)
            result = proc.communicate()
        
            print("完了しました\n")
        elif choice == "2":
            print("履修を手打ちで入力します")
            command = ["python", "import_enroll.py", " "]
            proc = subprocess.Popen(command)
            result = proc.communicate()
        
            print("完了しました\n")
        elif choice == "3":
            print("学生をCSVから入力します")
            command = ["python", "import_student.py", " "]
            proc = subprocess.Popen(command)
            result = proc.communicate()
        
            print("完了しました\n")
        elif choice == "4":
            print("教員をCSVから入力します")
            command = ["python", "import_teacher.py", " "]
            proc = subprocess.Popen(command)
            result = proc.communicate()
        
            print("完了しました")
        else:
            print("まだ他にできることはありません;;")
    elif choice == "3":
        print("何を閲覧する？\n")
        print("1:授業\n2:履修\n3:学生\n4:教員\n")
        choice = input("\n番号を入力>>").strip()
        if choice == "1":
            print("授業情報を閲覧します\n")
            command = ["python", "show_lessons.py", " "]
            proc = subprocess.Popen(command)
            result = proc.communicate() # 授業だけは完了
        
            print("完了しました\n")
        elif choice == "2":
            print("履修を手打ちで入力します")
            command = ["python", "import_enroll.py", " "]
            proc = subprocess.Popen(command)
            result = proc.communicate()
        
            print("完了しました\n")
        elif choice == "3":
            print("学生をCSVから入力します")
            command = ["python", "import_student.py", " "]
            proc = subprocess.Popen(command)
            result = proc.communicate()
        
            print("完了しました\n")
        elif choice == "4":
            print("教員をCSVから入力します")
            command = ["python", "import_teacher.py", " "]
            proc = subprocess.Popen(command)
            result = proc.communicate()
        
            print("完了しました")
        else:
            print("まだ他にできることはありません;;")
    elif choice == "4":
        print("何を削除する？\n")
        print("1:授業\n2:履修\n3:学生\n4:教員\n")
        choice = input("\n番号を入力>>").strip()
        if choice == "1":
            print("授業情報を削除します\n")
            command = ["python", "delete_lesson.py", " "]
            proc = subprocess.Popen(command)
            result = proc.communicate() # 
        
            print("完了しました\n")
        elif choice == "2":
            print("履修を手打ちで入力します")
            command = ["python", "import_enroll.py", " "]
            proc = subprocess.Popen(command)
            result = proc.communicate()
        
            print("完了しました\n")
        elif choice == "3":
            print("学生をCSVから入力します")
            command = ["python", "import_student.py", " "]
            proc = subprocess.Popen(command)
            result = proc.communicate()
        
            print("完了しました\n")
        elif choice == "4":
            print("教員をCSVから入力します")
            command = ["python", "import_teacher.py", " "]
            proc = subprocess.Popen(command)
            result = proc.communicate()
        
            print("完了しました")
        else:
            print("まだ他にできることはありません;;")
    elif choice == "0":
        print("終了します\n")
        exit()
    else:
        print("まだ他にできることはありません;;")