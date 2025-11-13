class Vehicle:
    def __init__(self, plate_number, fuel_level, mileage):
        self.plate_number = plate_number
        self.__fuel_level = fuel_level
        self.__mileage = mileage

    def drive(self, distance):
        fuel_needed = distance * 0.1
        if fuel_needed > self.__fuel_level:
            print(f"{self.plate_number}: Yetarli yonilg‘i yo‘q.")
        else:
            self.__fuel_level -= fuel_needed
            self.__mileage += distance
            print(f"{self.plate_number}: {distance} km yurdi. Qolgan yonilg‘i: {self.__fuel_level:.1f} L")

    def refuel(self, amount):
        self.__fuel_level += amount
        print(f"{self.plate_number}: {amount} L yonilg‘i quyildi. Hozirda: {self.__fuel_level:.1f} L")

    def _set_fuel_level(self, fuel_level):
        self.__fuel_level = fuel_level

    def _set_mileage(self, mileage):
        self.__mileage = mileage


class FleetManager:
    def update_vehicle(self, vehicle, fuel_level=None, mileage=None):
        if fuel_level is not None:
            vehicle._set_fuel_level(fuel_level)
        if mileage is not None:
            vehicle._set_mileage(mileage)
        print(f"{vehicle.plate_number}: ma’lumotlar yangilandi.")


class Driver:
    def drive_vehicle(self, vehicle, distance):
        vehicle.drive(distance)


vehicle1 = Vehicle("01A123BC", 20, 5000)
driver = Driver()
manager = FleetManager()

driver.drive_vehicle(vehicle1, 50)
driver.drive_vehicle(vehicle1, 200)
manager.update_vehicle(vehicle1, fuel_level=40)
driver.drive_vehicle(vehicle1, 300)
