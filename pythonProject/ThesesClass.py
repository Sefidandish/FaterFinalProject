import json_file
import course_selection_class
import datetime
import ProfessorClass
import StudentClass
class ThesesClass:
    def __init__(self):
        pass

    def find_max_id(self):
        file = json_file.JsonFile()
        data = file.read_file("theses.json")
        max_id = max(item['id'] for item in data)
        return max_id

    def add_defense_request(self, **kwargs):
        file = json_file.JsonFile()
        selection = course_selection_class.Course_selection_class()
        professor_id = selection.get_professor_id(int(kwargs["student_id"]))
        max_theses_id = ThesesClass.find_max_id(self)+1
        data = {
            "id": max_theses_id,
            "title": kwargs["title"],
            "abstract": kwargs["abstract"],
            "keywords": kwargs["keywords"],
            "student_id": kwargs["student_id"],
            "professor_id": professor_id,
            "pdf_path": kwargs["pdf_path"],
            "cover_image_path": kwargs["cover_image_path"],
            "Judges": "",
            "result": "",
            "status": "pending",
            "judge_date": "",
            "date": datetime.datetime.now().strftime("%Y/%m/%d")
        }
        file.edit_file(data, "theses.json")

    def defense_request_list(self, professor_id):
        file = json_file.JsonFile()
        data = file.read_file("theses.json")
        result = [d for d in data if int(d['professor_id']) == int(professor_id)]
        return result

    def get_student_id(self, theses_id):
        file = json_file.JsonFile()
        data = file.read_file("theses.json")
        result = next((d for d in data if d['id'] == theses_id), None)
        return result['student_id']

    def accept_theses_request(self, request_id, judge_date, internal_judge, external_judge):
        file = json_file.JsonFile()
        theses_requests = file.read_file("theses.json")
        for d in theses_requests:
            if d["id"] == request_id:
                d["status"] = "Accepted"
                d["judge_date"] = judge_date
                d["Judges"] = f"{internal_judge}, {external_judge}"
                break
        file.write_file(theses_requests, "theses.json")
        professor_data = file.read_file("professors.json")
        for d in professor_data:
            if f"{d['first_name']} {d['last_name']}" == internal_judge:
                c = d["judge_capacity"]
                d["judge_capacity"] = c - 1
                break
        file.write_file(professor_data, "professors.json")
        student_data = file.read_file("Student.json")
        for d in student_data:
            if d["student_id"] == int(ThesesClass.get_student_id(self,request_id)):
                d["Accepted_theses_request"] = "True"
                break
        file.write_file(student_data, "Student.json")

    def reject_theses_request(self, request_id):
        file = json_file.JsonFile()
        data = file.read_file("theses.json")
        for d in data:
            if d["id"] == request_id:
                d["status"] = "Rejected"
                break
        file.write_file(data,"theses.json")
        file = json_file.JsonFile()
        student_data = file.read_file("Student.json")
        for d in student_data:
            if d["student_id"] == int(ThesesClass.get_student_id(self, request_id)):
                d["Accepted_request"] = "False"
                break
        file.write_file(student_data, "Student.json")
    def get_student_theses_request(self, student_id):
        file = json_file.JsonFile()
        data = file.read_file("theses.json")
        result = [d for d in data if int(d['student_id']) == int(student_id)]
        return result

    def get_judges_list(self, professor_id):
        professor = ProfessorClass.ProfessorClass()
        file = json_file.JsonFile()
        data = file.read_file("theses.json")
        format_string1 = "%Y/%m/%d"
        professor_name = professor.GetProfessorFullName(professor_id)
        now = datetime.datetime.now()
        result = [d for d in data if professor_name in d['Judges'] and d['result'] == "" and now > datetime.datetime.strptime(d['judge_date'], format_string1)]
        return result

    def get_professor_id(self, theses_id):
        file = json_file.JsonFile()
        data = file.read_file('theses.json')
        result = next((d for d in data if d['id'] == int(theses_id)))
        return int(result['professor_id'])

    def score_theses(self, theses_id, score, judge_id):
        file = json_file.JsonFile()
        data = file.read_file("theses.json")
        for d in data:
            if d["id"] == theses_id:
                d["result"] = score
                break
        file.write_file(data, "theses.json")
        professor_data = file.read_file("professors.json")
        for d in professor_data:
            if d["professors_id"] == ThesesClass.get_professor_id(self, theses_id):
                d["Capacity"] = d["Capacity"] + 1
                break
        for d in professor_data:
            if d["professors_id"] == judge_id:
                d["judge_capacity"] = d["judge_capacity"] + 1
                break
        file.write_file(professor_data, "professors.json")

    def search_theses(self, text):
        student = StudentClass.Student()
        professor = ProfessorClass.ProfessorClass()
        file = json_file.JsonFile()
        data = file.read_file('theses.json')
        result = [d for d in data if d['result'] != "" and (text in d['title'] or text in d['abstract'] or text in
                                                             d['keywords'] or text in student.Get_student_name(int(d['student_id']))
                                                             or text in professor.GetProfessorFullName(int(d['professor_id']))or
                                                             text in d['Judges'] or text in d['judge_date'])]
        return result

    def is_exist(self, request_id):
        file = json_file.JsonFile()
        data = file.read_file('theses.json')
        result = next((d for d in data if d['id'] == int(request_id)), None)
        if result is None:
            return False
        else:
            return True