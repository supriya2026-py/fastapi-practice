class Email:
    def send(self, msg):
        print("Email sent:", msg)

class SMS:
    def send(self, msg):
        print("SMS sent:", msg)

class WhatsApp:
    def send(self, msg):
        print("WhatsApp sent:", msg)

def notify(channel, msg):
    channel.send(msg)

notify(Email(), "Hello")
notify(SMS(), "Hello")
notify(WhatsApp(), "Hello")