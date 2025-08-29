import StudentClass
import LessonClass
import ProfessorClass
import course_selection_class
import os
import shutil
import ThesesClass
from flask import Flask, request, jsonify
lesson = LessonClass.LessonClass()
student = StudentClass.Student()
selection = course_selection_class.Course_selection_class()
Professor = ProfessorClass.ProfessorClass()
theses = ThesesClass.ThesesClass()
def course_selections():
    selection_list = Professor.professor_selection_list(professor_id)
    for item in selection_list:
        print(
            f"{item['selection_id']}. student fullname:{student.Get_student_name(int(item['student_id']))} lesson:{lesson.Get_lesson_name(item['Lesson_id'])} selection date: {item["date"]} status:{item['status']}")
    if selection_list != []:
        select_id = int(input("please enter ID:"))
        accept = input("if you want to accept please enter Y and if you want to reject please enter N:").upper()
        if accept == "Y":
            c = Professor.Get_proffesor_capacity(int(professor_id))
            if 0 < c:
                Professor.accept_course_selection(select_id, int(professor_id), int(selection.Get_student_id(select_id)))
            else:
                print("your capacity is full")
        elif accept == "N":
            Professor.reject_course_selection(select_id, int(selection.Get_student_id(select_id)))
        else:
            print("please enter Y or N")
    else:
        print("you have no course selection")
def defense_requests():
    result = theses.defense_request_list(int(professor_id))
    for item in result:
        print(f"id:{item['id']} student name: {student.Get_student_name(int(item['student_id']))} "
              f"title:{item['title']} abstract:{item['abstract']} keywords:{item['keywords']} request "
              f"date:{item['date']} pdf path: {item['pdf_path']} cover image path: {item['cover_image_path']}"
              f" status:{item['status']} result: {item['result']} judge date: {item['judge_date']} Judges: {item['Judges']}")
    theses_id = int(input("please enter theses ID for accept or reject theses request"))
    theses_accept = input("if you want to accept the request please enter Y and if you want to reject enter N").upper()
    if theses_accept == 'Y':
        defence_date = input("please enter defense date:")
        flag = False
        while flag is False:
            internal_judges = input("please enter internal judge:")
            if Professor.Get_proffesor_judge_capacity(internal_judges) <= 0:
                input("this professors judge capacity is full ")
            else:
                flag = True
        external_judge = input("please enter external judge:")
        theses.accept_theses_request(theses_id, defence_date, internal_judges, external_judge)
    elif theses_accept == 'N':
        theses.reject_theses_request(theses_id)
    else:
        input("please enter Y or N")

def score():
    result = theses.get_judges_list(int(professor_id))
    for item in result:
        print(
            f"id:{item['id']} student name: {student.Get_student_name(int(item['student_id']))} title: {item['title']}")
    if result != []:
        theses_id = input("please enter theses ID:")
        score = input("please enter score:")
        theses.score_theses(int(theses_id), int(score), int(professor_id))
    else:
        print("you have No judge list")

def search_in_theses():
    text = input("please enter search text:")
    search_result = theses.search_theses(text)
    for item in search_result:
        r = ""
        if item['result'] != "" and int(item['result']) > 17 and int(item['result']) <= 20:
            r = "A"
        elif item['result'] != "" and int(item['result']) > 13 and int(item['result']) <= 17:
            r = "B"
        elif item['result'] != "" and int(item['result']) > 10 and int(item['result']) <= 13:
            r = "C"
        elif item['result'] != "" and int(item['result']) > 0 and int(item['result']) <= 10:
            r = "D"
        print(
            f"student name: {student.Get_student_name(int(item['student_id']))} professor: {Professor.GetProfessorFullName(int(item['professor_id']))}"
            f"title:{item['title']} abstract:{item['abstract']} keywords:{item['keywords']} request "
            f"date:{item['date']} pdf path: {item['pdf_path']} cover image path: {item['cover_image_path']}"
            f" status:{item['status']} result: {item['result']} judge date: {item['judge_date']} Judges: {item['Judges']}")

def select_course():
    if student.Get_student_Accepted_request(int(student_id)) != "True":
        lessons = lesson.ShowLessons()
        counter = 1
        for l in lessons:
            ProfessorName = Professor.GetProfessorFullName(l['professors_id'])
            if l['semester'] == 1:
                semester = "first semester"
            else:
                semester = "second semester"
            print(
                f"{counter}) course id:{l['Lesson_id']} title:{l['title']} professor:{ProfessorName} year:{l['year']} capacity: {l['capacity']} sources:{l['sources']} sessions:{l['sessions']} unit:{l['unit']} semester:{semester}")
            counter += 1
        course_id = int(input("to select lesson please enter course ID:"))
        selection.add_course_selection(course_id, student_id)
    else:
        print("You have chosen your course")

def course_requests():
    request_list = student.Get_student_requests(int(student_id))
    for item in request_list:
        print(
            f"{item['selection_id']}. professor fullname:{Professor.GetProfessorFullName(int(item['professors_id']))} lesson:{lesson.Get_lesson_name(item['Lesson_id'])} selection date: {item["date"]} status:{item['status']}")

def student_defense_request():
    if selection.is_defense_ready(int(student_id)) is True:
        title = input("please enter theses title:")
        abstract = input("please enter theses abstract:")
        keywords = input("please enter theses keywords:")
        pdf_path = "theses_PDF"
        pdf_file_name = f"thesis_{student_id}.pdf"
        source_path = input("please enter your theses PDF source path:")
        pdf_path = os.path.join(pdf_path, pdf_file_name)
        image_source_path = input("please enter image of first page source path:")
        cover_image_path = "first_page_image"
        image_file_name = f"image_{student_id}.jpg"
        cover_image_path = os.path.join(cover_image_path, image_file_name)
        sure = input("are you sure you want to defend? (please enter Y or N)").upper()
        if sure == "Y":
            theses.add_defense_request(title=title, abstract=abstract, keywords=keywords,
                                       cover_image_path=cover_image_path, student_id=student_id, pdf_path=pdf_path)
            shutil.copy2(image_source_path, cover_image_path)
            shutil.copy2(source_path, pdf_path)
        elif sure == "N":
            print("please try when you are ready")
        else:
            print("please enter Y or N")

    else:
        print("you are not ready for defense or your previous request is accepted")

def defense_request_List():
    result = theses.get_student_theses_request(int(student_id))
    for item in result:
        r = ""
        if item['result'] != "" and int(item['result']) > 17 and int(item['result']) <= 20:
            r = "A"
        elif item['result'] != "" and int(item['result'])>13 and int(item['result'])<=17:
            r = "B"
        elif item['result'] != "" and int(item['result'])>10 and int(item['result'])<=13:
            r = "C"
        elif item['result'] != "" and int(item['result'])>0 and int(item['result'])<=10:
            r = "D"
        print(f"id:{item['id']} "
                f"title:{item['title']} abstract:{item['abstract']} keywords:{item['keywords']} "
                f"professor: {Professor.GetProfessorFullName(int(item['professor_id']))} request "
                f"date:{item['date']} pdf path: {item['pdf_path']} cover image path: {item['cover_image_path']}"
                f" status:{item['status']} result: {item['result']}({r}) judge date: {item['judge_date']} Judges: {item['Judges']}")

def professor_change_password():
    new_password = input("please enter new password:")
    Professor.change_password(int(professor_id), new_password)

def student_change_password():
    new_password = input("please enter new password:")
    student.change_password(int(student_id), new_password)

def student_menu_selectio():
    menu_selection = input(
        "what do you want to do?\n 1) select course\n 2) course requests\n 3)defense request\n 4)defense request List\n 5)search in theses\n 6)change password")
    return menu_selection
def professor_list():
    menu_selection = input(
        "what do you want to do?\n 1) course selections\n 2)defense requests\n 3)score\n 4)search in theses\n 5)change password")
    return menu_selection
option = int(input("please select your role:\n 1)professor\n 2)Student"))
if option == 1:
    status = False
    while status is False:
        professor_id = input("please enter professor ID:")
        password = input("please enter password:")
        result = Professor.login(professor_id, password)
        status = result["status"]
    menu_selection = professor_list()
    if menu_selection == "1":
        course_selections()
    if menu_selection == "2":
        defense_requests()
    if menu_selection == "3":
        score()
    if menu_selection == "4":
        search_in_theses()
    if menu_selection == "5":
        professor_change_password()


elif option == 2:
    status = False
    while status is False:
        student_id = input("please enter student ID:")
        password = input("please enter password:")
        result = student.login(student_id, password)
        status = result["status"]
    menu_selection = student_menu_selectio()
    if menu_selection == "1":
        select_course()
    elif menu_selection == "2":
        course_requests()
    elif menu_selection == "3":
        student_defense_request()
    elif menu_selection == "4":
        defense_request_List()
    elif menu_selection == "5":
        search_in_theses()
    elif menu_selection == "6":
        student_change_password()
else:
    print("invalid input. please try again")
    option = int(input("please select your role:\n 1)professor\n 2)Student"))