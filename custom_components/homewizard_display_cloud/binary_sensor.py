from homeassistant.components.binary_sensor import BinarySensorDeviceClass, BinarySensorEntity
from homeassistant.const import EntityCategory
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
                new.extend([
                    DisplayMotionSensor(hub, dev_id),
                    DisplayOnlineSensor(hub, dev_id),
                ])
        if new:
            async_add_entities(new)

    hub.register_callback(check)
    check()

class DisplayBaseBinary(BinarySensorEntity):
    _attr_has_entity_name = True

    def __init__(self, hub, dev_id, name, suffix, dclass):
        self._hub, self._dev_id = hub, dev_id
        self._attr_name = name
        self._attr_unique_id = dev_id.replace("/", "_") + suffix
        self._attr_device_class = dclass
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

class DisplayMotionSensor(DisplayBaseBinary):
    def __init__(self, hub, dev_id):
        super().__init__(hub, dev_id, "Beweging", "_motion", BinarySensorDeviceClass.MOTION)

    @property
    def is_on(self):
        return self._hub.devices[self._dev_id]["state"].get("motion_state") == "motion"

class DisplayOnlineSensor(DisplayBaseBinary):
    _attr_entity_category = EntityCategory.DIAGNOSTIC

    def __init__(self, hub, dev_id):
        super().__init__(hub, dev_id, "Verbinding", "_online", BinarySensorDeviceClass.CONNECTIVITY)

    @property
    def is_on(self):
        return bool(self._hub.devices[self._dev_id]["info"].get("online", False))
