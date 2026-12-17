import asyncio
import json
import logging
import aiohttp
from homeassistant.config_entries import ConfigEntry
from homeassistant.const import CONF_EMAIL, CONF_PASSWORD, Platform
from homeassistant.core import HomeAssistant

DOMAIN = "homewizard_display_cloud"
PLATFORMS = [Platform.SENSOR, Platform.BINARY_SENSOR]
AUTH_URL = "https://" + ".".join(["api", "homewizardeasyonline", "com"]) + "/v1/auth/account/token"
LOC_URL = "https://" + ".".join(["homes", "api", "homewizard", "com"]) + "/locations"
WS_URL = "wss://" + ".".join(["energy-app-ws", "homewizard", "com"]) + "/ws/"
_LOGGER = logging.getLogger(__name__)

async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    hub = HomeWizardDisplayHub(hass, entry.data[CONF_EMAIL], entry.data[CONF_PASSWORD])
    hass.data.setdefault(DOMAIN, {})[entry.entry_id] = hub
    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    entry.async_create_background_task(hass, hub.run(), "hw_display_ws")
    return True

async def async_unload_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    ok = await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
    if ok:
        hass.data[DOMAIN].pop(entry.entry_id)
    return ok

class HomeWizardDisplayHub:
    def __init__(self, hass, email, password):
        self.hass, self.email, self.password = hass, email, password
        self.devices, self.callbacks = {}, []

    def register_callback(self, cb):
        self.callbacks.append(cb)

    def notify(self):
        for cb in self.callbacks:
            cb()

    async def get_token_and_displays(self, session):
        auth = aiohttp.BasicAuth(self.email, self.password)
        async with session.get(AUTH_URL, auth=auth) as resp:
            resp.raise_for_status()
            token = (await resp.json())["access_token"]
        headers = {"Authorization": "Bearer " + token}
        async with session.get(LOC_URL, headers=headers) as resp:
            resp.raise_for_status()
            locations = await resp.json()
        displays = [d for l in locations for d in l.get("devices", []) if d.get("type") == "display"]
        return token, displays

    async def _ping_loop(self, ws):
        while not ws.closed:
            await asyncio.sleep(25)
            await ws.send_json({"type": "ping"})

    async def run(self):
        while True:
            ping_task = None
            try:
                async with aiohttp.ClientSession() as session:
                    token, displays = await self.get_token_and_displays(session)
                    if not displays:
                        await asyncio.sleep(300)
                        continue
                    async with asyncio.timeout(1800):
                        async with session.ws_connect(WS_URL, heartbeat=30) as ws:
                            await ws.send_json({"type": "hello", "os": "android", "source": "app", "version": "1.0.1", "token": token})
                            for disp in displays:
                                dev_id = disp["device_id"]
                                self.devices.setdefault(dev_id, {"info": disp, "state": {}})
                                await ws.send_json({"type": "subscribe_device", "device": dev_id})
                            ping_task = asyncio.create_task(self._ping_loop(ws))
                            async for msg in ws:
                                if msg.type == aiohttp.WSMsgType.TEXT:
                                    self.handle_message(json.loads(msg.data))
                                elif msg.type in (aiohttp.WSMsgType.CLOSED, aiohttp.WSMsgType.ERROR):
                                    break
            except TimeoutError:
                _LOGGER.debug("HomeWizard Display Cloud sessie vernieuwen na 30 min")
            except Exception as err:
                _LOGGER.error("HomeWizard Display Cloud fout: %s", err)
                await asyncio.sleep(30)
            finally:
                if ping_task:
                    ping_task.cancel()

    def handle_message(self, data):
        t, dev_id = data.get("type"), data.get("device")
        if t == "display" and dev_id in self.devices:
            self.devices[dev_id]["info"].update(data)
            self.devices[dev_id]["state"] = data.get("state", {})
            self.notify()
        elif t == "json_patch" and dev_id in self.devices:
            state = self.devices[dev_id]["state"]
            for op in data.get("patch", []):
                if op.get("op") == "replace" and op.get("path", "").startswith("/state/"):
                    state[op["path"].replace("/state/", "")] = op.get("value")
            self.notify()
