import json
import datetime

from docgen import docugen
from scenariopick import s

malenames = ["Ivan", "Dimitri", "Marko", "Casimir", "Lev", "Laszlo", "Marek", "Daniel", "Viktor"]
"""Словарь мужских имён, необходимый для проверки пола, указанного в паспорте"""
femalenames = ["Anna", "Sofia", "Olga", "Vera", "Anya", "Emilia", "Zora", "Natalia", "Ludmila", "Svetlana", "Yulia"]
"""Словарь женских имён, необходимый для проверки пола, указанного в паспорте"""


def nameandidcheck(array):
    """Проверка имени и айди паспорта, используемых в документах
    
    Поскольку имя проверяемого и айди паспорта встречаются повсеместно во всём пакете документов, сверяем c каждым из документов в сценарии

    arg:
        array - пакет документов для активного ныне сценария

    Возвращает True при прохождении всех проверок и False при несоответствии
    """
    for i in range(1, len(array)):
        if json.load(open(array[i], mode="r", encoding="utf-8"))["info"]["NameofRegistration"] == json.load(open(array[0], mode="r", encoding="utf-8"))["info"]["NameofRegistration"] and \
           json.load(open(array[i], mode="r", encoding="utf-8"))["info"]["PassportId"] == json.load(open(array[0], mode="r", encoding="utf-8"))["info"]["Id"] and \
           len(json.load(open(array[0], mode="r", encoding="utf-8"))["info"]["NameofRegistration"]) > 6:
            return True
        else: False

def sexcheck(array):
    """Сверка имени проверяемого с указанным полом
    
    Поскольку пол проверяемого встречаются только в паспорте, делаем проверки только в нём

    arg:
        array - пакет документов для активного ныне сценария

    Возвращает True при прохождении всех проверок и False при несоответствии
    """
    for i in array:
        if (json.load(open(array[0], mode="r", encoding="utf-8"))["info"]["Sex"] == 'M' and json.load(open("passport.json", mode="r", encoding="utf-8"))["info"]["NameofRegistration"].split()[1] in malenames) or \
           (json.load(open(array[0], mode="r", encoding="utf-8"))["info"]["Sex"] == 'F' and json.load(open("passport.json", mode="r", encoding="utf-8"))["info"]["NameofRegistration"].split()[1] in femalenames):
            return True
        else: False

def expirationcheck(array):
    """Проверка срока действительности документа
    
    Для паспорта, разрешения на въезд и дипломатического удостоверения проходит сравнения даты истечения срока действия с нынешним таймстемпом
    Для справки о вакцинации используется сначала высчитывается срок действия, путём прибавления трёх лет к дате прививки и сравнения с нынешним таймстемпом

    arg:
        array - пакет документов для активного ныне сценария

    Возвращает True при прохождении всех проверок и False при несоответствии
    """
    for i in range(len(array)):
        if array[i] != "vaccine.json":
            if datetime.datetime.strptime(json.load(open(array[i], mode="r", encoding="utf-8"))["info"]["ExpirationDate"], '%Y/%m/%d') > datetime.datetime.now():
                return True
            else:
                return False
        elif array[i] == "vaccine.json":
            if datetime.datetime.strptime(json.load(open(array[i], mode="r", encoding="utf-8"))["info"]["Vaccine1-date"], '%Y/%m/%d') + datetime.timedelta(weeks=156) > datetime.datetime.now() and \
               datetime.datetime.strptime(json.load(open(array[i], mode="r", encoding="utf-8"))["info"]["Vaccine2-date"], '%Y/%m/%d') + datetime.timedelta(weeks=156) > datetime.datetime.now() and \
               datetime.datetime.strptime(json.load(open(array[i], mode="r", encoding="utf-8"))["info"]["Vaccine3-date"], '%Y/%m/%d') + datetime.timedelta(weeks=156) > datetime.datetime.now():
                return True
            else:
                return False

def sealcheck():
    """Проверка печати государства, присылающего дипломата
    
    Проверка производится путём сравнения с паспортом дипломата

    arg:
        array - пакет документов для активного ныне сценария

    Возвращает True при прохождении всех проверок и False при несоответствии
    """
    if json.load(open("passport.json", mode="r", encoding="utf-8"))["info"]["CountryOfOrigin"] == json.load(open("diplomat.json", mode="r", encoding="utf-8"))["info"]["CountrySeal"]:
        return True
    else:
        False
                

def playout():
    """Розыгрыш сценария
    
    Вызывает все функции, необходимые для проверки документов для данного сценария
    Описание каждого сценария см. в доке к ф-ии scenpicker()

    Возвращает уникальное сообщение о действительности всех документов при прохождении всех проверок и сообщение о недействительности документов при несоответствии
    """
    curscen = []
    if s == 1:
        curscen.extend(["passport.json"])
        if sexcheck(curscen) and expirationcheck(curscen):
            return 'Не забудьте паспорт, слава Арстоцке.'
        else:
            return 'Перепроверьте документы и приходите в следующую смену, слава Арстоцке'
    elif s == 2:
        curscen.extend(["passport.json", "permit.json"])
        if nameandidcheck(curscen) and sexcheck(curscen) and expirationcheck(curscen):
            return 'Все проверки пройдены, разрешение на въезд оставьте в корзине, слава Арстоцке.'
        else:
            return 'Перепроверьте документы и приходите в следующую смену, слава Арстоцке'
    elif s == 3:
        curscen.extend(["passport.json", "permit.json", "vaccine.json"])
        if nameandidcheck(curscen) and sexcheck(curscen) and expirationcheck(curscen):
            return 'Все проверки пройдены, будьте здоровы, слава Арстоцке.'
        else:
            return 'Перепроверьте документы и приходите в следующую смену, слава Арстоцке'
    elif s == 4:
        curscen.extend(["passport.json", "diplomat.json"])
        if nameandidcheck(curscen) and sexcheck(curscen) and expirationcheck(curscen) and sealcheck():
            return 'Статус дипломата подтверждён, слава Арстоцке.'
        else:
            return 'Перепроверьте документы и приходите в следующую смену, слава Арстоцке'
    elif s == 5:
        curscen.extend(["passport.json", "permit.json", "vaccine.json", "diplomat.json"])
        if nameandidcheck(curscen) and sexcheck(curscen) and expirationcheck(curscen) and sealcheck():
            return 'Весь пакет документов прошёл проверку, слава Арстоцке.'
        else:
            return 'Перепроверьте документы и приходите в следующую смену, слава Арстоцке'

print(playout())