# HomeWizard Energy Display (Cloud) for Home Assistant

An unofficial Home Assistant custom integration to read the built-in sensors of the **HomeWizard Energy Display** (`HWE-DSP`) via the HomeWizard Cloud WebSocket API.

> **Disclaimer:** This is an independent community project and is not affiliated with, endorsed, or supported by HomeWizard B.V.

## Supported Entities

Once configured, the integration creates a device for each HomeWizard Energy Display in your account with the following live sensors:

* **Temperature** (`°C`) – Built-in ambient temperature sensor
* **Humidity** (`%`) – Built-in relative humidity sensor
* **Illuminance** (`lm`) – Ambient light sensor
* **Motion** (`binary_sensor`) – Built-in presence/motion sensor

## Installation and Configuration via Marketplace

1. Open **Marketplace** in Home Assistant.
2. Click in the top right corner on **Add through link**.
3. Enter the URL.
4. Click **Add**, find **HomeWizard Energy Display (Cloud)** in Marketplace, and click **Download**.
5. Search for **HomeWizard Energy Display (Cloud)**, install and restart Home Assistant.
6. On the same screen **click setup**.
7. Enter the **Email** and **Password** of your HomeWizard Energy account.
