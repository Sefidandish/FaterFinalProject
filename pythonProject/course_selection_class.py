from datetime import datetime
from dateutil.relativedelta import relativedelta
import json_file
import LessonClass


class Course_selection_class:
    def __init__(self):
        pass
    def find_max_id(self):
        file = json_file.JsonFile()
        data = file.read_file("CourseSelection.json")
        max_id = max(item['selection_id'] for item in data)
        return max_id
    def add_course_selection(self, Lesson_id, student_id):
        file = json_file.JsonFile()
        lesson = LessonClass.LessonClass()
        professor_id = lesson.Get_professorID(Lesson_id)
        selection_id = Course_selection_class.find_max_id(self)+1
        data = {
            "selection_id": selection_id,
            "Lesson_id": Lesson_id,
            "student_id": student_id,
            "professors_id": professor_id,
            "status": "pending",
            "date": datetime.now().strftime("%Y/%m/%d")
        }
        file.edit_file(data, "CourseSelection.json")

    def Get_student_id(self, selection_id):
        file = json_file.JsonFile()
        data = file.read_file("CourseSelection.json")
        student = next((d for d in data if d['selection_id'] == int(selection_id)))
        return student['student_id']

    def is_defense_ready(self, student_id):
        file = json_file.JsonFile()
        data = file.read_file("CourseSelection.json")
        student = next((d for d in data if int(d['student_id']) == int(student_id)))
        format_string = "%Y/%m/%d"
        selected_time = datetime.strptime(student["date"], format_string)
        if datetime.now() >= selected_time+relativedelta(months=3) and student["status"] == "Accepted":
            return True
        else:
            return False

    def get_professor_id(self, student_id):
        file = json_file.JsonFile()
        data = file.read_file("CourseSelection.json")
        student = next((d for d in data if int(d['student_id']) == int(student_id) and d['status'] == "Accepted"))
        return student['professors_id']

    def is_exist(self, selection_id):
        file = json_file.JsonFile()
        data = file.read_file("CourseSelection.json")
        result = next((d for d in data if d['selection_id'] == int(selection_id)), None)
        if result is None:
            return False
        else:
            return True