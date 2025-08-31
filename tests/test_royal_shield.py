import sys
from pathlib import Path

# Ensure the repository root is on the Python path
sys.path.append(str(Path(__file__).resolve().parents[1]))

from royal_shield import RoyalShield


def test_send_sos():
    app = RoyalShield()
    contacts = ["Alice", "Bob"]
    assert app.send_sos(contacts) == ["SOS sent to Alice", "SOS sent to Bob"]


def test_share_location():
    app = RoyalShield()
    contacts = ["Alice"]
    location = (10.0, 20.0)
    assert app.share_location(contacts, location) == {"Alice": location}


def test_scan_apps():
    app = RoyalShield()
    installed = ["SafeApp", "MalwareFinder"]
    assert app.scan_apps(installed) == ["MalwareFinder"]


def test_data_breach_alert():
    app = RoyalShield()
    breached = ["example.com", "service.com"]
    assert app.data_breach_alert("example.com", breached)
    assert not app.data_breach_alert("other.com", breached)


def test_activate_camera():
    app = RoyalShield()
    assert app.activate_camera() == "Camera activated"


def test_is_always_on():
    app = RoyalShield()
    assert app.is_always_on()
