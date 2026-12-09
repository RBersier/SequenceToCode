from Driver import Driver
from Entreprise import Entreprise
from Vehicle import Vehicle

if __name__ == "__main__":
    driver = Driver("conducteur@example.com")
    vehicle = Vehicle("DEMO-001")
    entreprise = Entreprise(drivers=[driver], vehicles=[vehicle])
    entreprise.assign_vehicle_to_driver(vehicle.chassis_number, driver.email_address)
