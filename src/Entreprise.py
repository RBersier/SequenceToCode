from Driver import Driver
from Vehicle import Vehicle


class Entreprise:
    def __init__(self, drivers=(), vehicles=()) -> None:
        self.drivers = list(drivers)
        self.vehicles = list(vehicles)

    def assign_vehicle_to_driver(self, chassis_number: str, driver_email_address: str) -> None:
        driver = self._get_driver_by_email_address(driver_email_address)
        vehicle = self._get_vehicle_by_chassis_number(chassis_number)
        driver.take_vehicle(vehicle)

    def _get_driver_by_email_address(self, driver_email_address: str) -> Driver:
        for driver in self.drivers:
            if driver.email_address == driver_email_address:
                return driver
        raise LookupError(f"Aucun conducteur avec l'adresse {driver_email_address}.")

    def _get_vehicle_by_chassis_number(self, chassis_number: str) -> Vehicle:
        for vehicle in self.vehicles:
            if vehicle.chassis_number == chassis_number:
                return vehicle
        raise LookupError(f"Aucun véhicule avec le numéro de châssis {chassis_number}.")
