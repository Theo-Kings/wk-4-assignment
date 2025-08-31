# Base Class: SmartDevice
class SmartDevice:
    def __init__(self, brand, model, battery_level):
        self.brand = brand
        self.model = model
        self.__battery_level = battery_level  # encapsulated

    def __check_battery(self):
        if self.__battery_level < 10:
            print("⚠️ Battery low! Please charge soon.")
        else:
            print(f"Battery level: {self.__battery_level}%")

    def use_device(self, minutes):
        # simulate battery drain
        self.__battery_level = max(self.__battery_level - minutes * 2, 0)
        print(f"Using device for {minutes} minutes...")
        self.__check_battery()

    def charge(self, amount):
        self.__battery_level = min(self.__battery_level + amount, 100)
        print(f"Charging: +{amount}%")
        self.__check_battery()
class Smartphone(SmartDevice):
    def __init__(self, brand, model, battery_level, carrier):
        super().__init__(brand, model, battery_level)
        self.carrier = carrier

    # Polymorphic behavior: own interface
    def use_device(self, minutes):
        print(f"Opening apps for {minutes} minutes on your {self.brand} {self.model}.")
        super().use_device(minutes)

    def make_call(self, number):
        print(f"Calling {number} via {self.carrier} network...")
        self.use_device(2)
