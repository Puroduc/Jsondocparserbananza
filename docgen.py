import json
import random
import string
import datetime

surnamedict = ["Novak", "Ivanov", "Petrov", "Kovac", "Horvat", "Nowak", "Popescu", "Ionescu", "Dimitrov", "Georgiev", "Stojanovic", "Kowalski", "Novakov", "Dragomiovr", "Petrov", "Vukovic", "Ilic", "Moroz", "Shevchenko", "Belinsk"]
"""Словарь действительных фамилий для генератора, глобальный, т.к. используется повсеместно"""
namedict = ["Ivan", "Anna", "Sofia", "Dimitri", "Olga", "Vera", "Marko", "Anya", "Emilia", "Casimir", "Lev", "Laszlo", "Zora", "Marek", "Natalia", "Ludmila", "Svetlana", "Yulia", "Daniel", "Viktor"]
"""Словарь действительных имён для генератора, глобальный, т.к. используется повсеместно"""
statedict = ["Antegria", "Arstotzka", "Impor", "Kolechia", "Orbistan", "Republia", "Unitied Federation"]
"""Словарь действительных стран для генератора, глобальный, т.к. используется повсеместно"""

def successrate():
    """Высчитывает вероятность неверной ячейки с данными, в данной конфигурации с соотношением 95/5 действительных к ложным данным"""
    if random.randint(1, 20) < 20:
       return True
    else:
        return False
    
def gibberish():
    """Генерирует случайную строку заглавных латинских букв длинной 6."""
    return ''.join(random.choice(string.ascii_uppercase) for _ in range(6))

class docugen:
    """Генератор всех видов документов, используемых алгоритмом."""

    def passportgen():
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
        dic = {'info': {} }
        d = [{'NameofRegistration': json.load(open("passport.json", mode="r", encoding="utf-8"))["info"]["NameofRegistration"] if successrate() else gibberish()},
                {'PassportId': json.load(open("passport.json", mode="r", encoding="utf-8"))["info"]["Id"] if successrate() else gibberish() + '-' + gibberish()}, 
                {'EnterBy': (datetime.datetime.now() + datetime.timedelta(days=random.randint(-10, 5))).strftime('%Y/%m/%d')},
                {'Duration': str(datetime.timedelta(days=random.randint(3, 27)))}]
        for i in d:
            dic['info'].update(i)
        return dic

    with open('permit.json', 'w') as outfile:
        json.dump(permitgen(), outfile, indent=4)

    def vaccertgen():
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
        dic = {'info': {} }
        d = [{'NameofRegistration': json.load(open("passport.json", mode="r", encoding="utf-8"))["info"]["NameofRegistration"] if successrate() else gibberish()},
                {'PassportId': json.load(open("passport.json", mode="r", encoding="utf-8"))["info"]["Id"] if successrate() else gibberish() + '-' + gibberish()}, 
                {'CountrySeal': random.choice(statedict) if successrate() else gibberish()},
                {'ExpirationDate': (datetime.datetime.now() + datetime.timedelta(weeks=random.randint(-5, 52))).strftime('%Y/%m/%d')}]
        for i in d:
            dic['info'].update(i)
        return dic

    with open('diplomat.json', 'w') as outfile:
        json.dump(diplgen(), outfile, indent=4)