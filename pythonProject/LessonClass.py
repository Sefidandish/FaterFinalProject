import json_file
class LessonClass:
    def __init__(self):
        pass
    def ShowLessons(self):
        file = json_file.JsonFile()
        data = file.read_file('lesson.json')
        return data

    def Get_professorID(self, lessonID):
        file = json_file.JsonFile()
        data = file.read_file('lesson.json')
        result = next(d for d in data if d['Lesson_id'] == int(lessonID))
        return result["professors_id"]

    def Get_lesson_name(self, lessonID):
        file = json_file.JsonFile()
        data = file.read_file('lesson.json')
        result = next((d for d in data if d['Lesson_id'] == int(lessonID)))
        return result["title"]

    def is_exist(self, lesson_id):
        file = json_file.JsonFile()
        data = file.read_file("lesson.json")
        result = next((d for d in data if d['Lesson_id'] == int(lesson_id)), None)
        if result is None:
            return False
        else:
            return True

