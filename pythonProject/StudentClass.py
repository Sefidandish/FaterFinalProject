import json_file
import bcrypt
class Student:
    def login(self, student_id, password):
        file = json_file.JsonFile()
        data = file.read_file("Student.json")
        result = next((d for d in data if d['student_id'] == int(student_id)), None)
        if result != None:
            byte_entered_password = password.encode('utf-8')
            if bcrypt.checkpw(byte_entered_password, result['password'].encode('utf-8')):
                return {"status": True, "message": "login successful", "professor": result}
            else:
                return {"status": False, "message": "password is incorrect"}
        else:
            return {"status": False, "message": "username is incorrect"}

    def Get_student_name(self, student_id):
        file = json_file.JsonFile()
        data = file.read_file("Student.json")
        result = next((d for d in data if d['student_id'] == student_id), None)
        return f'{result['first_name']} {result['last_name']}'

    def Get_student_requests(self, student_id):
        file = json_file.JsonFile()
        data = file.read_file("CourseSelection.json")
        result = [d for d in data if int(d['student_id']) == int(student_id)]
        return result

    def Get_student_Accepted_request(self, student_id):
        file = json_file.JsonFile()
        data = file.read_file("Student.json")
        result = next((d for d in data if d['student_id'] == student_id), None)
        return f'{result['Accepted_request']}'

    def Get_student_theses_request_response(self, student_id):
        file = json_file.JsonFile()
        data = file.read_file("Student.json")
        result = next((d for d in data if d['student_id'] == student_id), None)
        return f'{result['Accepted_theses_request']}'

    def change_password(self, student_id, new_password):
        byte_password = new_password.encode('utf-8')
        salt = bcrypt.gensalt()
        hashed_password = bcrypt.hashpw(byte_password, salt)
        file = json_file.JsonFile()
        student_data = file.read_file("Student.json")
        for d in student_data:
            if d["student_id"] == student_id:
                d["password"] = hashed_password.decode("utf-8")
                break
        file.write_file(student_data, "Student.json")

    def is_exist(self, student_id):
        file = json_file.JsonFile()
        data = file.read_file("Student.json")
        result = next((d for d in data if d['student_id'] == int(student_id)), None)
        if result is None:
            return False
        else:
            return True