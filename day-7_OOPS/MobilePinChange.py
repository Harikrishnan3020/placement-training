class Mobile:

    def __init__(self, pin):
        self.pin = pin

    def change_pin(self, old_pin, new_pin):

        if old_pin == self.pin:

            if len(new_pin) == 4 and new_pin.isdigit():
                self.pin = new_pin
                print("PIN changed successfully")
            else:
                print("New PIN must contain 4 digits")

        else:
            print("Incorrect old PIN")

    def verify_pin(self, entered_pin):

        if entered_pin == self.pin:
            print("Correct PIN. Phone unlocked")
        else:
            print("Incorrect PIN")


# Main program
m = Mobile("1234")

m.verify_pin("1234")

m.change_pin("1234", "5678")

m.verify_pin("5678")