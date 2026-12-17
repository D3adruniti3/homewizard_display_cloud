# HomeWizard Energy Display (Cloud) for Home Assistant

[![hacs_badge](https://shields.io)](https://github.com)

An unofficial Home Assistant custom integration to read the built-in sensors of the **HomeWizard Energy Display** (`HWE-DSP`) via the HomeWizard Cloud WebSocket API.

> **Disclaimer:** This is an independent community project and is not affiliated with, endorsed, or supported by HomeWizard B.V.

## Supported Entities

Once configured, the integration creates a device for each HomeWizard Energy Display in your account with the following live sensors:

* **Temperature** (`°C`) – Built-in ambient temperature sensor
* **Humidity** (`%`) – Built-in relative humidity sensor
* **Illuminance** (`lm`) – Ambient light sensor
* **Motion** (`binary_sensor`) – Built-in presence/motion sensor

## Installation via HACS

1. Open **HACS** in Home Assistant.
2. Click the three dots (`⋮`) in the top right corner and select **Custom repositories**.
3. Add the URL `https://github.com` and select **Integration** as the category.
4. Click **Add**, find **HomeWizard Energy Display (Cloud)** in HACS, and click **Download**.
5. Restart Home Assistant.

## Configuration

1. Go to **Settings** → **Devices & Services**.
2. Click **+ Add Integration** in the bottom right corner.
3. Search for **HomeWizard Energy Display (Cloud)**.
4. Enter the **Email** and **Password** of your HomeWizard Energy account.
