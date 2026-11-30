
"""
AWARE - Bluetooth Low Energy communication.

Handles communication between the AWARE application
and the wearable wristband using Bluetooth Low Energy.
"""

import json

from bleak import BleakClient, BleakScanner


# These UUIDs must also be configured in the XIAO board's firmware.
AWARE_SERVICE_UUID = "12345678-1234-5678-1234-56789abcdef0"
AWARE_CHARACTERISTIC_UUID = "12345678-1234-5678-1234-56789abcdef1"

# Name advertised by the wristband.
AWARE_DEVICE_NAME = "AWARE_Wristband"


async def scan_for_aware_device(timeout=10.0):
    """
    Search for the AWARE wristband.

    Returns the device address if found,
    otherwise returns None.
    """

    print("Searching for AWARE wristband...")

    devices = await BleakScanner.discover(timeout=timeout)

    for device in devices:
        if device.name == AWARE_DEVICE_NAME:
            print("AWARE wristband found!")
            return device.address

    print("AWARE wristband not found.")
    return None


def validate_haptic_sequence(sequence):
    """Validate haptic instructions before transmission."""

    if not isinstance(sequence, list) or not sequence:
        raise ValueError("Haptic sequence must be a non-empty list.")

    if len(sequence) > 20:
        raise ValueError("Haptic sequence cannot exceed 20 steps.")

    for step in sequence:
        if not isinstance(step, dict):
            raise ValueError("Each haptic step must be a dictionary.")

        if not isinstance(step.get("vibration"), bool):
            raise ValueError("Each step needs a boolean vibration value.")

        duration = step.get("duration_ms")
        intensity = step.get("intensity")

        if not isinstance(duration, int) or isinstance(duration, bool):
            raise ValueError("Duration must be an integer.")

        if not 1 <= duration <= 5000:
            raise ValueError("Duration must be between 1 and 5000 ms.")

        if not isinstance(intensity, (int, float)) or isinstance(intensity, bool):
            raise ValueError("Intensity must be a number.")

        if not 0.0 <= intensity <= 1.0:
            raise ValueError("Intensity must be between 0 and 1.")


async def send_haptic_sequence(address, sequence):
    """
    Connect to the AWARE wristband and transmit
    a JSON-encoded haptic sequence.

    Requires compatible wristband firmware.
    """

    validate_haptic_sequence(sequence)

    payload = {
        "device": "AWARE",
        "steps": sequence
    }

    message = json.dumps(payload).encode("utf-8")

    if len(message) > 500:
        raise ValueError(
            "Message is too large for the initial BLE protocol."
        )

    print("Connecting to AWARE wristband...")

    async with BleakClient(address) as client:

        if not client.is_connected:
            raise ConnectionError("Could not connect to wristband.")

        print("Connected to AWARE wristband.")

        await client.write_gatt_char(
            AWARE_CHARACTERISTIC_UUID,
            message,
            response=True
        )

        print("Haptic instructions sent successfully.")

    return True


async def send_alert_to_wristband(sequence):
    """
    Find the AWARE wristband and send a haptic alert.
    """

    address = await scan_for_aware_device()

    if address is None:
        raise ConnectionError("AWARE wristband was not found.")

    return await send_haptic_sequence(address, sequence)
