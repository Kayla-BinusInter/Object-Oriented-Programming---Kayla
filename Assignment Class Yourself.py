class me:
    def __init__(self, name, age, gender, favbook):
        self.name = name
        self.age = age
        self.gender = gender
        self.favbook = favbook

    def sleep(self):
        print("I have a bad sleep schedule")
    
    def read(self):
        print(f"I like reading a lot of fictional books like {self.favbook}")

me = me("Kayla", 18, "Female", "Assistant to the Villain")
print(f"My name is {me.name}, I am {me.age} years old, I am {me.gender}.")

me.sleep()
me.read()