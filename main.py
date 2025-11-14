# print("salom")
# 3  darsiki
import csv
from datetime import datetime
import os


KONTAKT_FILE = "kontakt.csv"
SMS_FILE = "sms.csv"




def load_contacts():
    contacts = {}
    try:
        with open(KONTAKT_FILE, mode="r", newline="", encoding="utf-8") as f:
            reader = csv.reader(f)
            for row in reader:
                if len(row) == 2:
                    name, phone = row
                    contacts[name] = phone
    except FileNotFoundError:
        pass
    return contacts


def save_contact(name, phone):
    with open(KONTAKT_FILE, mode="a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([name, phone])


def view_contacts():
    contacts = load_contacts()
    if not contacts:
        print(" Kontaktlar mavjud emas.")
    else:
        print("\n Kontaktlar ro‘yxati:")
        for name, phone in contacts.items():
            print(f"{name}: {phone}")


def add_contact():
    name = input("Ism kiriting: ")
    phone = input("Telefon raqamini kiriting: ")
    contacts = load_contacts()
    if name in contacts:
        print("Bu ism allaqachon mavjud.")
    else:
        save_contact(name, phone)
        print(f" {name} kontaktlar ro‘yxatiga qo‘shildi.")



def save_sms(name, phone, message, status):
    with open(SMS_FILE, mode="a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        writer.writerow([name, phone, message, status, time])


def send_sms():
    contacts = load_contacts()
    if not contacts:
        print("Avval kontakt qo‘shing.")
        return

    name = input("Kimga SMS yuborasiz (ism)? ")
    if name not in contacts:
        print("Bunday ism kontaktlar orasida yo‘q.")
        return

    message = input("SMS matnini kiriting: ")
    phone = contacts[name]
    print(f"\n {phone} raqamiga SMS yuborilmoqda...")
    print(" SMS yuborildi!")
    save_sms(name, phone, message, "SMS yuborildi")
    print(" SMS faylga yozildi.")


def view_sms_history():
    try:
        with open(SMS_FILE, mode="r", newline="", encoding="utf-8") as f:
            reader = csv.reader(f)
            sms_list = list(reader)
            if not sms_list:
                print(" SMS tarixi bo‘sh.")
                return
            print("\n Yuborilgan SMSlar tarixi:")
            for i, row in enumerate(sms_list, start=1):
                name, phone, msg, status, time = row
                print(f"{i}. {time} | {name} ({phone}) - {status}: {msg}")
    except FileNotFoundError:
        print(" SMS tarixi fayli mavjud emas.")


def delete_sms():
    try:
        with open(SMS_FILE, mode="r", newline="", encoding="utf-8") as f:
            reader = list(csv.reader(f))

        if not reader:
            print(" SMS tarixi bo‘sh, o‘chirish uchun hech narsa yo‘q.")
            return

        view_sms_history()
        index = int(input("\nQaysi SMSni o‘chirmoqchisiz (raqamini kiriting): "))

        if 1 <= index <= len(reader):
            deleted_sms = reader.pop(index - 1)
            with open(SMS_FILE, mode="w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerows(reader)
            print(f"️ {deleted_sms[0]} ({deleted_sms[1]}) SMS o‘chirildi.")
        else:
            print(" Noto‘g‘ri raqam.")
    except FileNotFoundError:
        print(" SMS fayli topilmadi.")
    except ValueError:
        print(" Raqamni to‘g‘ri kiriting.")



def menu():
    while True:
        print("\n  Kontaktlar va SMS yuborish tizimi ")
        print("1. Kontakt qo‘shish")
        print("2. Kontaktlarni ko‘rish")
        print("3. SMS yuborish")
        print("4. SMS tarixini ko‘rish")
        print("5. SMS o‘chirish")
        print("6. Chiqish")

        tanlov = input("Tanlovingiz: ")

        if tanlov == "1":
            add_contact()
        elif tanlov == "2":
            view_contacts()
        elif tanlov == "3":
            send_sms()
        elif tanlov == "4":
            view_sms_history()
        elif tanlov == "5":
            delete_sms()
        elif tanlov == "6":
            print(" Dasturdan chiqildi.")
            break
        else:
            print(" Noto‘g‘ri tanlov, qayta urinib ko‘ring.")


if __name__ == "__main__":
    menu()

    # 2 darsiki
from tkinter.font import names

kotakt={
    " ID:+1555555575":{

        "phone-number":"+1555555575",
        "name":"ismoil",
        "age":22,
        "email":"ismoil_bro@gmail.com"

 },
    " ID:+1555555555":{
        "phone-number":"+1555555555",
        "name":"bilol",
        "age":22,
        "email":"biloll_bro@gmail.com"
    }

}
# print(kotakt)



def add_kontakt(d: dict):
    s = {}
    s["name"] = input("Введите имя: ")
    s["age"] = input("Введите возраст: ")
    s["email"] = input("Введите email: ")
    s["phone"] = input("Введите номер телефона: ")
    d[len(d) + 1] = s
    print("Контакт добавлен!\n")


def view_kontakt(d: dict):
    if not d:
        print("Контактов нет.\n")
        return
    for k, v in d.items():
        print(f'id: {k} | name: {v["name"]} | age: {v["age"]} | email: {v["email"]} | phone: {v["phone"]}')
    print()


def kontakt_manager(d: dict):
    while True:
        kod = input("1. Просмотр контактов\n2. Добавить контакт\n3. Выход\nВведите номер: ")
        if kod == "1":
            view_kontakt(d)
        elif kod == "2":
            add_kontakt(d)
        elif kod == "3":
            print("Выход из программы.")
            break
        else:
            print("Неверный ввод, попробуйте снова.\n")



kontakt = {}
kontakt_manager(kontakt)

import re

v= r'[^@ \t\r\n]+@[^@ \t\r\n]+\.[^@ \t\r\n]+'
email='ibroximixtiyorov'
s= r'^[\+]?[(]?[0-9]{3}[)]?[-\s\.]?[0-9]{3}[-\s\.]?[0-9]{4,6}$'
phone_number='+998946481989'

if re.match(s, phone_number):
    if re.match(s, email):
        print("ha")
    # 1 darsiki



online_market = {
    "156322": {
        "title": "iPhone 16 Pro",
        "price": "1100$",
        "year": 2024,
        "type": "phone"
    },
    "156323": {
        "title": "Artel TV",
        "price": "300$",
        "year": 2023,
        "type": "TV"
    },
    "156324": {
        "title": "HP PC",
        "price": "1000$",
        "year": 2025,
        "type": "PC"
    }
}
#




import json
import os


FILE_NAME = os.path.join(os.path.dirname(__file__), "data.json")

def load_data():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r", encoding="utf-8") as f:
            return json.load(f)
    else:

        data = {
            "156322": {"title": "iPhone 16 Pro", "price": "1100$", "year": 2024, "type": "phone"},
            "156323": {"title": "Artel TV", "price": "300$", "year": 2023, "type": "TV"},
            "156324": {"title": "HP PC", "price": "1000$", "year": 2025, "type": "PC"}
        }
        with open(FILE_NAME, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4, ensure_ascii=False)
        print(" Fayl data.json yaratildi!")
        return data



def save_data(data):
    with open(FILE_NAME, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)


def add_texnika(d: dict):
    s = {}
    s["title"] = input("Введите модель: ")
    s["price"] = input("Введите цену: ")
    s["year"] = input("Введите год выпуска: ")
    s["type"] = input("Введите тип (например: phone, TV, PC): ")

    new_id = str(int(max(d.keys(), key=lambda x: int(x))) + 1)
    d[new_id] = s
    save_data(d)
    print(" Техника добавлена!\n")


def view_online_market(d: dict):
    if not d:
        print(" Нет товаров в магазине.\n")
        return
    print("\n Список товаров:")
    for k, v in d.items():
        print(f'id: {k} | title: {v["title"]} | price: {v["price"]} | year: {v["year"]} | type: {v["type"]}')
    print()


def delete_item(d: dict):
    id_to_delete = input("Введите ID товара для удаления: ")
    if id_to_delete in d:
        del d[id_to_delete]
        save_data(d)
        print("️ Товар удалён.\n")
    else:
        print(" Такого ID нет.\n")


def search_by_year(d: dict):
    year = input("Введите год выпуска: ")
    found = False
    for k, v in d.items():
        if str(v["year"]) == year:
            print(f'id: {k} | title: {v["title"]} | price: {v["price"]} | type: {v["type"]}')
            found = True
    if not found:
        print(" Товаров этого года нет.\n")
    print()


def search_by_type(d: dict):
    t = input("Введите тип (например: phone, TV, PC): ")
    found = False
    for k, v in d.items():
        if v["type"].lower() == t.lower():
            print(f'id: {k} | title: {v["title"]} | price: {v["price"]} | year: {v["year"]}')
            found = True
    if not found:
        print(" Товаров этого типа нет.\n")
    print()


def online_market_manager():
    online_market = load_data()

    while True:

        print("1. Просмотр товаров")
        print("2. Добавить технику")
        print("3. Удалить товар")
        print("4. Поиск по году выпуска")
        print("5. Поиск по типу")
        print("6. Выход")
        kod = input("Выберите действие: ")

        if kod == "1":
            view_online_market(online_market)
        elif kod == "2":
            add_texnika(online_market)
        elif kod == "3":
            delete_item(online_market)
        elif kod == "4":
            search_by_year(online_market)
        elif kod == "5":
            search_by_type(online_market)
        elif kod == "6":
            print(" Выход из программы.")
            break
        else:
            print(" Неверный выбор, попробуйте снова.\n")


if __name__ == "__main__":
    online_market_manager()
