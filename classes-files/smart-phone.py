class camera:
    def cam(self):
        print("camera in smart phone")

class music:
    def song(self):
        print("song in smart phone")

class apps:
    def other_apps(self):
        print("other apps in phone")

class smart_phone(camera, music, apps):
    def __init__(self, price):
        self.price = price

    def phone(self):
        print("price is", self.price)

obj1 = smart_phone(20000)
obj1.cam()
obj1.phone()