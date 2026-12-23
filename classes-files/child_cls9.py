class camera:
    def cam(self):
        print("camera in smart phone")
class music:
    def song(self):
        print("song in smart phone")
class apps:
    def other_apps(self):
        print("other apps in phone")
class smart_phone(camera,music,apps):
    def phone(self):
        print("contains other apps")

obj1 = smart_phone()
obj1.cam()
obj1.song()
obj1.other_apps()
obj1.phone()