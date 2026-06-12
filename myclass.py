# class Student:
#     id = 1
#     name = "Roshan"
#     age = 21

#     def greet(self):
#         print("Hello good afternoon")

# s = Student()

# print(s.id)
# print(s.name)
# print(s.age)

# s.greet()


# class User:
#     def __init__(self):
#         print("Init constructor connected")
#         print("Init constructor connected")
#         print("Init constructor connected")
#         print("Init constructor connected")

#     def greet(self):
#         print("Hello greeting from mindrisers")

# u = User()
# u.greet()



class Login:
    def __init__(self, username, password):
        self.username = username
        self.password = password

    def enter_username(self):
        print("Entering username:", self.username)

    def enter_password(self):
        print("Entering password:", self.password)


obj = Login("standard_user", "secret_sauce")

obj.enter_username()
obj.enter_password()


