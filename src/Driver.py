from Exception import VehicleAlreadyAssignedException
from Person import Person
from Vehicle import Vehicle


class Driver(Person):
    def take_vehicle(self, vehicle: Vehicle) -> None:
        if vehicle.assigned_driver is not None:
            raise VehicleAlreadyAssignedException("Ce véhicule est déjà affecté à un conducteur.")
        vehicle.assigned_driver = self
