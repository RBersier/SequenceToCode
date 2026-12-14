class DriverNotFoundException(Exception):
    """Aucun conducteur ne correspond à l'adresse e-mail demandée."""


class VehicleNotFoundException(Exception):
    """Aucun véhicule ne correspond au numéro de châssis demandé."""


class VehicleAlreadyAssignedException(Exception):
    """Le véhicule est déjà affecté à un conducteur."""
