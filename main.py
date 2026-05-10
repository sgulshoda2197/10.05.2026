# 1-m
class Book :
    def __init__(self,title, author,):
        self.title = title
        self.author = author


    def info(self):
        print(f'{self.title} - {self.author}')


class Library:
    def __init__(self, name, kitob):
        self.name = name
        self.kitob = kitob

    def kitob_qoshish(kitob):
        set.kitob.append(kitob)
        print(f'Yangi kitob qoshildi:{kitob.title}')

    def library_info(self):
        print(f'library :{self.name}')
        for book in self.kitob:
            book.info()

b1 = Book("otgan kunlar",'Abdulla Qodiry')
b2 = Book('Mehrobdan CHayon','Abdulla Qodiry')
roy =[b1,b2]

l1 = Library('Milliy kutubxona:',roy)
l1 .library_info()


# 2-m
class Student:
    def __init__(self, name, ball):
        self.name = name
        self.ball = ball

    def info(self):
        print(f'{self.name} - {self.ball}')


class Group:
    def __init__(self, guruh_nomi, talabalar=None):
        self.guruh_nomi = guruh_nomi
        self.talabalar = talabalar if talabalar else []

    def talaba_qoshish(self, talaba):
        self.talabalar.append(talaba)
        print(f'Yangi talaba qo‘shildi: {talaba.name}')

    def guruh_info(self):
        print(f'Group: {self.guruh_nomi}')
        for student in self.talabalar:
            student.info()


s1 = Student('Ali', 85)
s2 = Student('Vali', 90)

roy = [s1, s2]

g1 = Group('Milliy guruh', roy)
g1.guruh_info()

print()

s3 = Student('Soli', 70)
g1.talaba_qoshish(s3)

print()
g1.guruh_info()

3-m
class Food:
    def __init__(self, nomi, narxi):
        self.nomi = nomi
        self.narxi = narxi

    def info(self):
        print(f"{self.nomi} - {self.narxi} so'm")


class Restaurant:
    def __init__(self, title, menu=[]):
        self.title = title
        self.menu = menu

    def taom_qoshish(self, taom):
        self.menu.append(taom)
        print(f"Yangi taom qo'shildi: {taom.nomi}")

    def menu_info(self):
        print(f"Restoran: {self.title}")

        for food in self.menu:
            food.info()


f1 = Food("Osh", 35000)
f2 = Food("Lag'mon", 28000)

roy = [f1, f2]

r1 = Restaurant("Oybek", roy)
r1.menu_info()

f3 = Food("Shurva", 25000)
r1.taom_qoshish(f3)

# 4-m
class Patitent:
    def __init__(self,ism,yosh):
        self.ism = ism
        self.yosh = yosh
    def info(self):
        print(f'{self.ism}- {self.yosh}')

class Hospital:
    def __init__(self,nomi, bemorlar=[]):
        self.nomi = nomi
        self.bemorlar = bemorlar if bemorlar else[]

    def bemor_qoshish(self,bemor):
        self.bemorlar.append(bemor)
        print(f'Yangi bemorlar qoshildi:{self.bemorlar.ism}')

    def shifoxona_info(self):
        print(f'Hospital:{self.nomi}')
        for patitent in self .bemorlar:
            patitent.info()

p1 = Patitent('Akbar',35)
p2 =  Patitent("Zulfiya",28)

roy = [p1,p2]

h1 = Hospital('Ibn Sino',roy)
h1.shifoxona_info()
print()
p3 = Patitent('hamid',30)
h1.bemor_qoshish(p3)

print()
h1.bemor_qoshish()


# 5-m
class Teacher:
    def __init__(self, ism, fan):
        self.ism = ism
        self.fan = fan

    def info(self):
        return f"{self.ism} - fan: {self.fan}"


class School:
    def __init__(self, nomi):
        self.nomi = nomi
        self.oqituvchilar = []

    def oqituvchi_qoshish(self, oqituvchi):
        self.oqituvchilar.append(oqituvchi)
        print(f"Yangi o'qituvchi qo'shildi: {oqituvchi.ism}")

    def maktab_info(self):
        print(f"Maktab: {self.nomi}")
        for oqituvchi in self.oqituvchilar:
            print(oqituvchi.info())


# O'qituvchilar yaratish
t1 = Teacher("Sardor", "Matematika")
t2 = Teacher("Nilufar", "Ingliz tili")
t3 = Teacher("Kamola", "Biologiya")

maktab = School("45-maktab")
maktab.oqituvchi_qoshish(t1)
maktab.oqituvchi_qoshish(t2)


maktab.maktab_info()


maktab.oqituvchi_qoshish(t3)










