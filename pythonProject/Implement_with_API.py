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
Professor = ProfessorClass.ProfessorClass()
selection = course_selection_class.Course_selection_class()
theses = ThesesClass.ThesesClass()
app = Flask(__name__)


@app.route('/professor/login', methods=['POST'])
def professor_login():
    data = request.json
    professor_id = data['professor_id']
    password = data['password']

    result = Professor.login(professor_id, password)

    if result["status"]:
        menu = {
            "1": "course selections",
            "2": "defense requests",
            "3": "score",
            "4": "search in theses",
            "5": "change password"
        }
        return jsonify({
            "status": "success",
            "professor_id": professor_id,
            "menu": menu
        }), 200
    else:
        return jsonify({"status": "failed", "message": result["message"]}), 401


@app.route('/student/login', methods=['POST'])
def student_login():
    data = request.json
    student_id = data['student_id']
    password = data['password']

    result = student.login(int(student_id), password)

    if result["status"]:
        menu = {
            "1": "select course",
            "2": "course requests",
            "3": "defense request",
            "4": "defense request List",
            "5": "search in theses",
            "6": "change password"
        }
        return jsonify({"status": "success", "student_id": student_id, "menu": menu}), 200
    else:
        return jsonify({"status": "failed", "message": result["message"]}), 401

@app.route('/professor/menu', methods=['POST'])
def professor_menu():
    data = request.json
    professor_id = data.get("professor_id")
    selection = data.get("menu_selection")

    if selection == "1":
        course_list = Professor.professor_selection_list(professor_id)
        return jsonify({"action": "course selections", "data": course_list})
    elif selection == "2":
        defense_list = theses.defense_request_list(professor_id)
        return jsonify({"action": "defense requests", "data": defense_list})
    elif selection == "3":
        judge_list = theses.get_judges_list(int(professor_id))
        return jsonify({"action": "defense requests", "data": judge_list})
    elif selection == "4":
        return jsonify({"action": "search in theses"})
    elif selection == "5":
        return jsonify({"action": "change password"})
    else:
        return jsonify({"error": "invalid menu selection"}), 400

@app.route('/professor/course-selection/action', methods=['POST'])
def professor_course_action():
    data = request.json
    professor_id = data.get("professor_id")
    student_id = data.get("student_id")
    action = data.get("action")
    selection_id = data.get("selection_id")
    if not Professor.is_exist(professor_id):
        return jsonify({"status": "incorrect professor ID"}), 401
    if not student.is_exist(student_id):
        return jsonify({"status": "incorrect student ID"}), 401
    if not selection.is_exist(selection_id):
        return jsonify({"status": "incorrect selection ID"}), 401
    if str.upper(action) == "ACCEPT":
        Professor.accept_course_selection(int(selection_id), int(professor_id), int(student_id))
        return jsonify({"status": "Accepted"}), 200
    if str.upper(action) == "REJECT":
        Professor.reject_course_selection(int(selection_id), int(student_id))
        return jsonify({"status": "Rejected"}), 200
    return jsonify({"status": "Fail"}), 401

@app.route('/professor/defense-selection/action', methods=['POST'])
def professor_defense_action():
    data = request.json
    action = data.get("action")
    request_id = data.get("request_id")
    judge_date = data.get("judge_date", "")
    internal_judge = data.get("internal_judge", "")
    external_judge = data.get("external_judge", "")
    if not theses.is_exist(request_id):
        return jsonify({"status": "incorrect request ID"}), 401
    if str.upper(action) == "ACCEPT":
        if judge_date != "" and internal_judge != "" and external_judge != "":
            theses.accept_theses_request(int(request_id),judge_date,internal_judge,external_judge)
        else:
            return jsonify({"Error": "incomplete Inputs"}), 401
        return jsonify({"status": "Accepted"}), 200
    if str.upper(action) == "REJECT":
        theses.reject_theses_request(int(request_id))
        return jsonify({"status": "Rejected"}), 200
    return jsonify({"status": "Fail"}), 401

@app.route('/professor/score', methods=['POST'])
def professor_score():
    data = request.json
    professor_id = data.get("professor_id")
    theses_id = data.get("theses_id")
    score = data.get("score")
    if not Professor.is_exist(professor_id):
        return jsonify({"status": "incorrect professor ID"}), 401
    if not theses.is_exist(theses_id):
        return jsonify({"status": "incorrect theses ID"}), 401
    theses.score_theses(int(theses_id), int(score), int(professor_id))
    return jsonify({"status": "Accepted"}), 200

@app.route('/search', methods=['POST'])
def search():
    data = request.json
    text = data.get("text")
    search_data = theses.search_theses(text)
    return jsonify({"data": search_data}), 200

@app.route('/professor/change_password', methods=['POST'])
def change_password():
    data = request.json
    professor_id = data.get("professor_id")
    new_password = data.get("new_password")
    if not Professor.is_exist(professor_id):
        return jsonify({"Error": "incorrect professor ID"}), 401
    else:
        Professor.change_password(int(professor_id), new_password)
        return jsonify({"status": "password changed"}), 200

@app.route('/student/menu', methods=['POST'])
def student_menu():
    data = request.json
    student_id = data.get("student_id")
    selection = data.get("selection")
    if not student.is_exist(int(student_id)):
        return jsonify({"Error": "incorrect student ID"}), 401
    if selection == "1":
        if student.Get_student_Accepted_request(int(student_id)) != "True":
            course_list = lesson.ShowLessons()
            return jsonify({"action": "select course", "data": course_list})
        else:
            return jsonify({"Error": "You have chosen your course"})
    elif selection == "2":
        student_course_list = student.Get_student_requests(int(student_id))
        return jsonify({"action": "student course list", "data": student_course_list})
    elif selection == "3":
        return jsonify({"action": "request defense"})
    elif selection == "4":
        result = theses.get_student_theses_request(int(student_id))
        return jsonify({"action": "defense request list", "defense request list": result})
    elif selection == "5":
        return jsonify({"action": "search in theses"})
    elif selection == "6":
        return jsonify({"action": "change password"})
    else:
        return jsonify({"error": "invalid menu selection"}), 400

@app.route('/student/select_course', methods=['POST'])
def select_course():
    data = request.json
    course_id = data.get("course_id")
    student_id = data.get("student_id")
    if not student.is_exist(int(student_id)):
        return jsonify({"Error": "incorrect student ID"}), 401
    if not lesson.is_exist(course_id):
        return jsonify({"Error": "incorrect Lesson ID"}), 401
    selection.add_course_selection(int(course_id), int(student_id))
    return jsonify({"status": "request added"}), 200

@app.route('/student/student_defense_request', methods=['POST'])
def student_defense_request():
    data = request.json
    student_id = data.get("student_id")
    if selection.is_defense_ready(int(student_id)) is True:
        title = data.get("title", "")
        abstract = data.get("abstract", "")
        keywords = data.get("keywords", "")
        pdf_path = "theses_PDF"
        pdf_file_name = f"thesis_{student_id}.pdf"
        source_path = data.get("source_path", "")
        pdf_path = os.path.join(pdf_path, pdf_file_name)
        image_source_path = data.get("image_source_path", "")
        cover_image_path = "first_page_image"
        image_file_name = f"image_{student_id}.jpg"
        cover_image_path = os.path.join(cover_image_path, image_file_name)
        theses.add_defense_request(title=title, abstract=abstract, keywords=keywords,
                                   cover_image_path=cover_image_path, student_id=student_id, pdf_path=pdf_path)
        shutil.copy2(image_source_path, cover_image_path)
        shutil.copy2(source_path, pdf_path)
        return jsonify({"status": "request added"}), 200
    else:
        return jsonify({"Error": "you are not ready for defense or your previous request is accepted"}), 400

@app.route('/student/change_password', methods=['POST'])
def student_change_password():
    data = request.json
    student_id = data.get("student_id")
    new_password = data.get("new_password")
    if not student.is_exist(student_id):
        return jsonify({"Error": "incorrect student ID"}), 401
    else:
        student.change_password(int(student_id), new_password)
        return jsonify({"status": "password changed"}), 200

if __name__ == '__main__':
    app.run(debug=True)
