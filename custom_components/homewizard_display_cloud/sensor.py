from homeassistant.components.sensor import SensorDeviceClass, SensorEntity, SensorStateClass
from homeassistant.const import EntityCategory, PERCENTAGE, UnitOfTemperature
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
                    DisplaySensor(hub, dev_id, "Temperatuur", "active_temperature_ext_c", SensorDeviceClass.TEMPERATURE, UnitOfTemperature.CELSIUS),
                    DisplaySensor(hub, dev_id, "Luchtvochtigheid", "active_humidity_pct", SensorDeviceClass.HUMIDITY, PERCENTAGE),
                    DisplaySensor(hub, dev_id, "Lichtsterkte", "active_light_lmn", None, "lm"),
                    DisplayWifiSensor(hub, dev_id),
                ])
        if new:
            async_add_entities(new)

    hub.register_callback(check)
    check()

class DisplaySensor(SensorEntity):
    _attr_has_entity_name = True
    _attr_state_class = SensorStateClass.MEASUREMENT

    def __init__(self, hub, dev_id, name, key, dclass, unit):
        self._hub, self._dev_id, self._key = hub, dev_id, key
        self._attr_name = name
        self._attr_unique_id = dev_id.replace("/", "_") + "_" + key
        self._attr_device_class = dclass
        self._attr_native_unit_of_measurement = unit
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
    def native_value(self):
        val = self._hub.devices[self._dev_id]["state"].get(self._key)
        return round(val, 1) if isinstance(val, float) else val

class DisplayWifiSensor(DisplaySensor):
    _attr_entity_category = EntityCategory.DIAGNOSTIC
    _attr_icon = "mdi:wifi"

    def __init__(self, hub, dev_id):
        super().__init__(hub, dev_id, "Wi-Fi signaal", "wifi_strength", None, PERCENTAGE)

    @property
    def native_value(self):
        return self._hub.devices[self._dev_id]["info"].get("wifi_strength")
