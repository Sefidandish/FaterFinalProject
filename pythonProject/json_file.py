import json
class JsonFile:
    def read_file(self, file_name):
        with open(f'DataBase/{file_name}', 'r') as f:
            data = json.load(f)
        return data
    def write_file(self, data, file_name):
        with open(f'DataBase/{file_name}', 'w') as f:
            json.dump(data, f, indent=4)

    def edit_file(self, new_data, file_name):
        data = JsonFile.read_file(self, file_name)
        data.append(new_data)
        JsonFile.write_file(self, data, file_name)
