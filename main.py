import requests
import json
import urllib.parse
import time


class CAT:
    base_url = 'https://cataas.com/cat/says'

    def __init__(self, text=None):

        if text is None:
            while True:
                text = input('Введите текст: ')
                if text.strip():
                    break
        self.text = text


    def get_url(self):
        encoded_text = urllib.parse.quote(self.text)
        return f"{self.base_url}/{encoded_text}"


class YADISK:
    base_url = 'https://cloud-api.yandex.net/v1/disk/resources'


    def __init__(self, token = None):
        if token is None:
            token = input('Введите токен: ')
        self.headers = {'Authorization': f'OAuth {token}'}


    def create_folder(self, path):

        create_folder_url = f'{self.base_url}?path={path}'
        response = requests.put(f'{create_folder_url}',
                                headers=self.headers)
        if response.status_code == 201:
            print('Папка создана')
        elif response.status_code == 409:
            print('Папка уже существует')
        else:
            print(f'Ошибка: {response.status_code}')


    def upload_file(self, cat_object, path):

        params = {
            'url': cat_object.get_url(),
            'path': f'{path}/{cat_object.text}.jpg'
        }
        response = requests.post(f'{self.base_url}/upload',
                                 headers=self.headers,
                                 params=params)
        if response.status_code == 202:
            print('Файл загружен')
        elif response.status_code == 409:
            print('Файл уже существует')
        else:
            print(f'Ошибка: {response.status_code}')


    def file_info(self, cat_object, path):

        params = {
            'path': f'{path}/{cat_object.text}.jpg',
            }
        response = requests.get( f'{self.base_url}',
                                 params=params,
                                 headers=self.headers)
        if response.status_code == 200:
            data = response.json()
            size_bytes = data.get('size', 0)
            size_kb = size_bytes / 1024
            print('Информация о файле')
            print(f'Размер: {size_kb:.2f} КБ')
            return response.json()
        else:
            print(f'Ошибка: {response.status_code}')


    def save_to_json(self, data, filename="file_info.json"):

        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        print(f"Данные сохранены в файл '{filename}'")


cat = CAT()
yadisk = YADISK()
name_group = 'PD-154'
create_folder = yadisk.create_folder(name_group)
upload_file = yadisk.upload_file(cat,name_group)
time.sleep(2)
file_info = yadisk.file_info(cat,name_group)
save_to_json = yadisk.save_to_json(file_info)


