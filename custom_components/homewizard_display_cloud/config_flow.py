import aiohttp
import voluptuous as vol
from homeassistant import config_entries
from homeassistant.const import CONF_EMAIL, CONF_PASSWORD

DOMAIN = "homewizard_display_cloud"
AUTH_URL = "https://" + ".".join(["api", "homewizardeasyonline", "com"]) + "/v1/auth/account/token"

async def validate_login(email: str, password: str) -> str | None:
    async with aiohttp.ClientSession() as session:
        auth = aiohttp.BasicAuth(email, password)
        async with session.get(AUTH_URL, auth=auth) as resp:
            if resp.status == 401:
                return "invalid_auth"
            if resp.status != 200:
                return "cannot_connect"
            return None

class HomeWizardDisplayConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    VERSION = 1

    async def async_step_user(self, user_input=None):
        errors = {}
        if user_input is not None:
            email = user_input[CONF_EMAIL]
            await self.async_set_unique_id(email.lower())
            self._abort_if_unique_id_configured()
            try:
                err = await validate_login(email, user_input[CONF_PASSWORD])
                if err:
                    errors["base"] = err
                else:
                    return self.async_create_entry(title=email, data=user_input)
            except Exception:
                errors["base"] = "cannot_connect"

        schema = vol.Schema({vol.Required(CONF_EMAIL): str, vol.Required(CONF_PASSWORD): str})
        return self.async_show_form(step_id="user", data_schema=schema, errors=errors)

    async def async_step_reconfigure(self, user_input=None):
        errors = {}
        entry = self._get_reconfigure_entry()
        if user_input is not None:
            email = entry.data[CONF_EMAIL]
            new_pw = user_input[CONF_PASSWORD]
            try:
                err = await validate_login(email, new_pw)
                if err:
                    errors["base"] = err
                else:
                    return self.async_update_reload_and_abort(
                        entry, data={CONF_EMAIL: email, CONF_PASSWORD: new_pw}
                    )
            except Exception:
                errors["base"] = "cannot_connect"

        schema = vol.Schema({vol.Required(CONF_PASSWORD): str})
        return self.async_show_form(step_id="reconfigure", data_schema=schema, errors=errors)
