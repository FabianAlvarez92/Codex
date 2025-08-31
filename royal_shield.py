class RoyalShield:
    """Simple representation of the Royal Shield safety app."""

    def __init__(self):
        # Royal Shield is always on once instantiated
        self._always_on = True

    def send_sos(self, contacts):
        """Simulate sending an SOS alert to a list of contacts."""
        return [f"SOS sent to {contact}" for contact in contacts]

    def share_location(self, contacts, location):
        """Share a location tuple with contacts."""
        return {contact: location for contact in contacts}

    def scan_apps(self, installed_apps):
        """Identify apps with names indicating they may be unsafe."""
        return [app for app in installed_apps if "malware" in app.lower()]

    def data_breach_alert(self, service, breached_services):
        """Return True if the service is in the breached services list."""
        return service in breached_services

    def activate_camera(self):
        """Simulate activating the device camera."""
        return "Camera activated"

    def is_always_on(self):
        """Check whether Royal Shield is always on."""
        return self._always_on
