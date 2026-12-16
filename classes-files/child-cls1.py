class Game:
    def play(self):
        print("Play game!")


class Calls:
    def call(self):
        print("Make calls!")


class Music:
    def song(self):
        print("Play songs!")


class SmartPhone(Game, Calls, Music):
    def pic(self):
        print("Take photos!")


phone = SmartPhone()
phone.call()
phone.play()
phone.song()
phone.pic()