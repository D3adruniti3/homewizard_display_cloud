from homeassistant.components.binary_sensor import BinarySensorDeviceClass, BinarySensorEntity
from homeassistant.helpers.device_registry import DeviceInfo
from . import DOMAIN

async def async_setup_entry(hass, entry, async_add_entities):
    hub = hass.data[DOMAIN][entry.entry_id]
    created = set()

    def check():
        new = []
        for dev_id, dev in hub.devices.items():
            if dev_id not in created and dev["state"]:
                created.add(dev_id)
                new.append(DisplayMotionSensor(hub, dev_id))
        if new:
            async_add_entities(new)

    hub.register_callback(check)
    check()

class DisplayMotionSensor(BinarySensorEntity):
    _attr_has_entity_name = True
    _attr_name = "Beweging"
    _attr_device_class = BinarySensorDeviceClass.MOTION

    def __init__(self, hub, dev_id):
        self._hub, self._dev_id = hub, dev_id
        self._attr_unique_id = dev_id.replace("/", "_") + "_motion"
        hub.register_callback(self.async_write_ha_state)

    @property
    def device_info(self) -> DeviceInfo:
        info = self._hub.devices[self._dev_id]["info"]
        return DeviceInfo(
            identifiers={(DOMAIN, self._dev_id)},
            name=info.get("name", "HomeWizard Display"),
            manufacturer="HomeWizard",
            model=info.get("model", "HWE-DSP"),
            sw_version=info.get("version"),
        )

    @property
    def is_on(self):
        return self._hub.devices[self._dev_id]["state"].get("motion_state") == "motion"
