from Person import Person

class Driver(Person):
    def take_vehicle(self, vehicle) -> None:
        if vehicle.assigned_driver is not None:
            raise RuntimeError("Ce véhicule est déjà affecté à un conducteur.")
        vehicle.assigned_driver = self
