import json
import random
import string
import datetime

surnamedict = ["Novak", "Ivano", "Petro", "Kovac", "Horvat", "Nowak", "Popescu", "Ionescu", "Dimitro", "Georgino", "Stojanovic", "Kowalski", "Novako", "Dragomiovr", "Petro", "Vukovic", "Ilic", "Moroz", "Shevchenko", "Belinsk"]
"""Словарь действительных фамилий для генератора."""
namedict = ["Ivan", "Anna", "Sofia", "Dimitri", "Olga", "Vera", "Marko", "Anya", "Emilia", "Casimir", "Lev", "Laszlo", "Zora", "Marek", "Natalia", "Ludmila", "Svetlana", "Yulia", "Daniel", "Viktor"]
"""Словарь действительных имён для генератора."""
statedict = ["Antegria", "Arstotzka", "Impor", "Kolechia", "Orbistan", "Republia", "Unitied Federation"]
"""Словарь действительных стран для генератора."""

def successrate():
    """Высчитывает вероятность ложной ячейки с данными, в данной конфигурации с соотношением 95/5 действительных к ложным."""
    if random.randint(1, 20) != 20:
       return True
    else:
        return False
    
def gibberish():
    """Генерирует случайную строку заглавных латинских букв длинной 6."""
    return ''.join(random.choice(string.ascii_uppercase) for _ in range(6))

class docugen:
    """Генератор всех видов документов, используемых алгоритмом.
    
    Генерирует документы в соответствии с активным ныне сценарием
    """

    def passportgen():
        """Генератор паспортов. Используется во всех сценариях.
        
        Данные:
            'NameofRegistration': ФИ проверяемого - образуется из случайно взятых из соответствующих словарей фамилии и имени
            'Sex': Пол проверяемого - выбирается путём коинтосса
            'CountryOfOrigin': Страна рождения проверяемого - случайным образом берётся из словаря
            'ExpirationDate': Срок истечения действия документа - генерируется случайным образом с возможностью быть просроченным
            'Id': Айди паспорта, используемый при оформлении всего сопутствующего пакета документов - образуется из двух склеенных строк gibberish
        """
        dic = {'info': {} }
        d = [{'NameofRegistration': random.choice(surnamedict) + " " + random.choice(namedict) if successrate() else gibberish()}, 
             {'Sex': 'M' if random.randint(1, 2) == 2 else 'F'}, 
             {'CountryOfOrigin': random.choice(statedict) if successrate() else "Cobrastan"}, 
             {'ExpirationDate': (datetime.datetime.now() + datetime.timedelta(weeks=random.randint(-10, 52))).strftime('%Y/%m/%d')},
             {'Id': gibberish() + '-' + gibberish()}]
        for i in d:
            dic['info'].update(i)
        return dic
    
    with open('passport.json', 'w') as outfile:
        json.dump(passportgen(), outfile, indent=4)

    def permitgen():
        """Генератор разрешений на въезд. Используется в сценариях 
        
        Данные:
            'NameofRegistration': ФИ проверяемого
            'PassportId': Айди паспорта проверяемого 
            'ExpirationDate': Крайняя дата въезда по разрешению
        """
        dic = {'info': {} }
        d = [{'NameofRegistration': json.load(open("passport.json", mode="r", encoding="utf-8"))["info"]["NameofRegistration"] if successrate() else gibberish()},
             {'PassportId': json.load(open("passport.json", mode="r", encoding="utf-8"))["info"]["Id"] if successrate() else gibberish() + '-' + gibberish()}, 
             {'ExpirationDate': (datetime.datetime.now() + datetime.timedelta(days=random.randint(-10, 5))).strftime('%Y/%m/%d')}]
        for i in d:
            dic['info'].update(i)
        return dic

    with open('permit.json', 'w') as outfile:
        json.dump(permitgen(), outfile, indent=4)

    def vaccertgen():
        """Генератор справке о вакцинации. Используется в сценариях 
        
        Данные:
            'NameofRegistration': ФИ проверяемого
            'PassportId': Айди паспорта проверяемого 
            'Vaccine1-date': Дата третьей крайней вакцинации
            'Vaccine2-date': Дата второй крайней вакцинации
            'Vaccine3-date': Дата первой крайней вакцинации
            'Duration': Срок действия справки (статичен, всегда равен 3 годам)
        """
        dic = {'info': {} }
        d = [{'NameofRegistration': json.load(open("passport.json", mode="r", encoding="utf-8"))["info"]["NameofRegistration"] if successrate() else gibberish()}, 
             {'PassportId': json.load(open("passport.json", mode="r", encoding="utf-8"))["info"]["Id"] if successrate() else gibberish() + '-' + gibberish()},
             {'Vaccine1-date': (datetime.datetime.now() + datetime.timedelta(weeks=random.randint(-170, 0))).strftime('%Y/%m/%d')},
             {'Vaccine2-date': (datetime.datetime.now() + datetime.timedelta(weeks=random.randint(-170, 0))).strftime('%Y/%m/%d')},
             {'Vaccine3-date': (datetime.datetime.now() + datetime.timedelta(weeks=random.randint(-170, 0))).strftime('%Y/%m/%d')},
             {'Eligible for': '3 years'}]
        for i in d:
            dic['info'].update(i)
        return dic
    
    with open('vaccine.json', 'w') as outfile:
        json.dump(vaccertgen(), outfile, indent=4)

    def diplgen():
        """Генератор дипломатического удостоверения. Используется в сценариях 
        
        Данные:
            'NameofRegistration': ФИ проверяемого
            'PassportId': Айди паспорта проверяемого 
            'CountrySeal': Печать страны, присылающей дипломата
            'ExpirationDate': Срок истечения действия дипломатического удостоверения
        """
        dic = {'info': {} }
        d = [{'NameofRegistration': json.load(open("passport.json", mode="r", encoding="utf-8"))["info"]["NameofRegistration"] if successrate() else gibberish()},
             {'PassportId': json.load(open("passport.json", mode="r", encoding="utf-8"))["info"]["Id"] if successrate() else gibberish() + '-' + gibberish()}, 
             {'CountrySeal': json.load(open("passport.json", mode="r", encoding="utf-8"))["info"]["CountryOfOrigin"] if successrate() else random.choice(statedict)},
             {'ExpirationDate': (datetime.datetime.now() + datetime.timedelta(weeks=random.randint(-5, 52))).strftime('%Y/%m/%d')}]
        for i in d:
            dic['info'].update(i)
        return dic

    with open('diplomat.json', 'w') as outfile:
        json.dump(diplgen(), outfile, indent=4)