import json
import random
import string
import datetime

from docgen import docugen
from scenariopick import s

malenames = ["Ivan", "Dimitri", "Marko", "Casimir", "Lev", "Laszlo", "Marek", "Daniel", "Viktor"]
femalenames = ["Anna", "Sofia", "Olga", "Vera", "Anya", "Emilia", "Zora", "Natalia", "Ludmila", "Svetlana", "Yulia"]

def nameandidcheck(array):
    for i in range(1, len(array)):
        if json.load(open(array[i], mode="r", encoding="utf-8"))["info"]["NameofRegistration"] == json.load(open(array[0], mode="r", encoding="utf-8"))["info"]["NameofRegistration"] and \
        json.load(open(array[i], mode="r", encoding="utf-8"))["info"]["PassportId"] == json.load(open(array[0], mode="r", encoding="utf-8"))["info"]["Id"] and \
        len(json.load(open(array[0], mode="r", encoding="utf-8"))["info"]["NameofRegistration"]) > 6:
            return True
        else: False

def sexcheck(array):
    for i in array:
        if (json.load(open(array[0], mode="r", encoding="utf-8"))["info"]["Sex"] == 'M' and json.load(open("passport.json", mode="r", encoding="utf-8"))["info"]["NameofRegistration"].split()[1] in malenames) or \
        (json.load(open(array[0], mode="r", encoding="utf-8"))["info"]["Sex"] == 'F' and json.load(open("passport.json", mode="r", encoding="utf-8"))["info"]["NameofRegistration"].split()[1] in femalenames):
            return True
        else: False

def expirationcheck(array):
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
    if json.load(open("passport.json", mode="r", encoding="utf-8"))["info"]["CountryOfOrigin"] == json.load(open("diplomat.json", mode="r", encoding="utf-8"))["info"]["CountrySeal"]:
        return True
    else:
        False
                

def playout():
    curscen = []
    if s == 1:
        curscen.extend(["passport.json"])
        if sexcheck(curscen) and expirationcheck(curscen):
            return 'okidoki'
    elif s == 2:
        curscen.extend(["passport.json", "permit.json"])
        if nameandidcheck(curscen) and sexcheck(curscen) and expirationcheck(curscen):
            return 'okidoki'
    elif s == 3:
        curscen.extend(["passport.json", "permit.json", "vaccine.json"])
        if nameandidcheck(curscen) and sexcheck(curscen) and expirationcheck(curscen):
            return 'okidoki'
    elif s == 4:
        curscen.extend(["passport.json", "diplomat.json"])
        if nameandidcheck(curscen) and sexcheck(curscen) and expirationcheck(curscen) and sealcheck():
            return 'okidoki'
    elif s == 5:
        curscen.extend(["passport.json", "permit.json", "vaccine.json", "diplomat.json"])
        if nameandidcheck(curscen) and sexcheck(curscen) and expirationcheck(curscen) and sealcheck():
            return 'okidoki'

print(s, playout())