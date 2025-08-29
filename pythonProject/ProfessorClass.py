import json_file
import bcrypt

class ProfessorClass:
    def __init__(self):
        pass
    def GetProfessorFullName(self, professor_id):
        file = json_file.JsonFile()
        data = file.read_file('professors.json')
        result = next((d for d in data if d['professors_id'] == int(professor_id)))
        return f"{result['first_name']} {result['last_name']}"

    def login(self, professor_id, password):
        file = json_file.JsonFile()
        data = file.read_file("professors.json")
        result = next((d for d in data if d['professors_id'] == int(professor_id)), None)

        if result is not None:
            byte_entered_password = password.encode('utf-8')
            if bcrypt.checkpw(byte_entered_password, result['password'].encode('utf-8')):
                return {"status": True, "message": "login successful", "professor": result}
            else:
                return {"status": False, "message": "password is incorrect"}
        else:
            return {"status": False, "message": "username is incorrect"}
    def accept_course_selection(self, selection_id, professor_id, student_id):
        file = json_file.JsonFile()
        selection_data = file.read_file("CourseSelection.json")
        for d in selection_data:
            if d["selection_id"] == selection_id:
                d["status"] = "Accepted"
                break
        file.write_file(selection_data,"CourseSelection.json")
        professor_data = file.read_file("professors.json")
        for d in professor_data:
            if d["professors_id"] == professor_id:
                c = d["Capacity"]
                d["Capacity"] = c - 1
                break
        file.write_file(professor_data, "professors.json")
        student_data = file.read_file("Student.json")
        for d in student_data:
            if d["student_id"] == student_id:
                d["Accepted_request"] = "True"
                break
        file.write_file(student_data, "Student.json")
    def reject_course_selection(self, selection_id, student_id):
        file = json_file.JsonFile()
        data = file.read_file("CourseSelection.json")
        for d in data:
            if d["selection_id"] == selection_id:
                d["status"] = "Rejected"
                break
        file.write_file(data,"CourseSelection.json")
        file = json_file.JsonFile()
        student_data = file.read_file("Student.json")
        for d in student_data:
            if d["student_id"] == student_id:
                d["Accepted_request"] = "False"
                break
        file.write_file(student_data, "Student.json")

    def professor_selection_list(self, professorID):
        file = json_file.JsonFile()
        data = file.read_file("CourseSelection.json")
        result = [d for d in data if d['professors_id'] == int(professorID)]
        return result

    def Get_proffesor_capacity(self, professor_id):
        file = json_file.JsonFile()
        data = file.read_file("professors.json")
        result = next((d for d in data if d['professors_id'] == int(professor_id)), None)
        return result["Capacity"]

    def Get_proffesor_judge_capacity(self, professor_full_name):
        file = json_file.JsonFile()
        data = file.read_file("professors.json")
        result = next((d for d in data if f"{d['first_name']} {d['last_name']}" == professor_full_name), None)
        return result["judge_capacity"]

    def change_password(self, professor_id, new_password):
        byte_password = new_password.encode('utf-8')
        salt = bcrypt.gensalt()
        hashed_password = bcrypt.hashpw(byte_password, salt)
        file = json_file.JsonFile()
        professor_data = file.read_file("professors.json")
        for d in professor_data:
            if d["professors_id"] == professor_id:
                d["password"] = hashed_password.decode("utf-8")
                break
        file.write_file(professor_data, "professors.json")

    def is_exist(self, professor_id):
        file = json_file.JsonFile()
        data = file.read_file("professors.json")
        result = next((d for d in data if d['professors_id'] == int(professor_id)), None)
        if result is None:
            return False
        else:
            return True






