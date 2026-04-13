class Animal(object):
    def __init__(self, age):
        self.age = age
        self.name = None
    def __str__(self):
        return "animal: " + str(self.name) + ": " + str(self.age)
    def get_age(self):
        return self.age
    def get_name(self):
        return self.name
    def set_age(self, newage):
        self.age = newage
    def set_name(self, newname=""): # 为 newname 提供了一个默认值 ""（空字符串）
        self.name = newname
        

# def make_animals(L1, L2):
#     """ L1 is a list of ints and L2 is a list of str
#     L1 and L2 have the same length
#     Creates a list of Animals the same length as L1 and L2.
#     An animal object at index i has the age and name
#     c  orresponding to the same index in L1 and L2, respectively. """
#     animals_lst = []
#     for i in range(len(L1)):
#         animals_lst.append(Animal(L1[i])) # 传入年龄，创建所有动物构成的列表
#         animals_lst[i].set_name(L2[i])
#     return animals_lst

# #For example:
# L1 = [2,5,1]
# L2 = ["blobfish", "crazyant", "parafox"]
# animals = make_animals(L1, L2)
# print(animals) # note this prints a list of animal objects
# for i in animals: # this loop prints the individual animals
#     print(i)


# class Cat(Animal):
#     def speak(self):
#         print("meow")
#     def __str__(self):
#         return "cat: " + str(self.name) + ": " + str(self.age)

# c = Cat(5)
# print(c.get_name())
# c.set_name('fluffy')
# print(c)
# c.speak()
# print(c.get_age())


# class Person(Animal):
#     def __init__(self, name, age):
#         Animal.__init__(self, age)
#         self.set_name(name)
#         self.friends = []
#     def get_friends(self):
#         return self.friends.copy()
#     def add_friends(self, fname):
#         if fname not in self.friends:
#             self.friends.append(fname)
#     def speak(self):
#         print("Hello")
#     def age_diff(self, other):
#         diff = self.age - other.age
#         print(abs(diff), "year difference")
#     def __str__(self):
#         return "Person: " + str(self.name) + ":" + str(self.age)

# def make_pets(d):
#     """ d is a dict mapping a Person obj to a Cat obj
#     Prints, on each line, the name of a person, a colon, and the
#     name of that person's cat """
#     for u,v in d.items():
#         print (str(u.get_name()) + ":" + str(v.get_name()))

# p1 = Person("ana", 86)
# p2 = Person("james", 7)
# c1 = Cat(1)
# c1.set_name("furball")
# c2 = Cat(1)
# c2.set_name("fluffsphere")
# d = {p1:c1, p2:c2}
# make_pets(d) # prints ana:furball
#              #        james:fluffsphere


# import random
# class Student(Person):
#     def __init__(self, name, age, major=None):
#         Person.__init__(self, name, age)
#         self.major = major
#     def change_major(self, major):
#         self.major = major
#     def spreak(self):
#         r = random.random()
#         if r < 0.25:
#             print('i have homework')
#         elif 0.25 <= r <= 0.5:
#             print('i need sleep')
#         elif 0.5 <= r <= 0.75:
#             print('i should eat')
#         else:
#             print('i am still zooming')
#     def __str__(self):
#         return "student: " + str(self.name) + ": " + str(self.age)
    

class Rabbit(Animal):
    tag = 1
    def __init__(self, age, parent1=None, parent2=None):
        Animal.__init__(self, age)
        self.parent1 = parent1
        self.parent2 = parent2
        self.rid = Rabbit.tag # rid 应该是 rabbit id 的意思
        Rabbit.tag += 1
    def get_rid(self):
        return str(self.rid).zfill(5)
    def get_parent1(self):
        return self.parent1
    def get_parent2(self):
        return self.parent2
    def __add__(self, other):
        return Rabbit(0, self, other)
    def __equal__(self, other):
        parents_same = (self.parent1.rid == other.parent1.rid and self.parent2.rid == other.parent2.rid)
        parents_opp = (self.parent1.rid == other.parent2.rid and self.parent2.rid == other.parent1.rid)
        return parents_same or parents_opp

