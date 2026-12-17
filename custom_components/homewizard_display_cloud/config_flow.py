import aiohttp
import voluptuous as vol
from homeassistant import config_entries
from homeassistant.const import CONF_EMAIL, CONF_PASSWORD

DOMAIN = "homewizard_display_cloud"
AUTH_URL = "https://" + ".".join(["api", "homewizardeasyonline", "com"]) + "/v1/auth/account/token"

class HomeWizardDisplayConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    VERSION = 1

    async def async_step_user(self, user_input=None):
        errors = {}
        if user_input is not None:
            email = user_input[CONF_EMAIL]
            password = user_input[CONF_PASSWORD]
            await self.async_set_unique_id(email.lower())
            self._abort_if_unique_id_configured()
            try:
                async with aiohttp.ClientSession() as session:
                    auth = aiohttp.BasicAuth(email, password)
                    async with session.get(AUTH_URL, auth=auth) as resp:
                        if resp.status == 401:
                            errors["base"] = "invalid_auth"
                        elif resp.status != 200:
                            errors["base"] = "cannot_connect"
                        else:
                            return self.async_create_entry(title=email, data=user_input)
            except Exception:
                errors["base"] = "cannot_connect"

        schema = vol.Schema({vol.Required(CONF_EMAIL): str, vol.Required(CONF_PASSWORD): str})
        return self.async_show_form(step_id="user", data_schema=schema, errors=errors)
