# HomeWizard Energy Display (Cloud) for Home Assistant

*Available in <img src="https://flagcdn.com/w20/gb.png" width="18" alt="EN"> English | Beschikbaar in <img src="https://flagcdn.com/w20/be.png" width="18" alt="NL"> <img src="https://flagcdn.com/w20/nl.png" width="18" alt="NL"> Nederlands*

---

## <img src="https://flagcdn.com/w40/gb.png" width="36" alt="EN"> English

An unofficial Home Assistant custom integration to read the built-in sensors of the **HomeWizard Energy Display** (`HWE-DSP`) via the HomeWizard Cloud WebSocket API.

> **Disclaimer:** This is an independent community project and is not affiliated with, endorsed, or supported by HomeWizard B.V.

### Supported Entities

Once configured, the integration creates a device for each HomeWizard Energy Display in your account with the following entities:

* **Temperature** (`°C`) – Built-in ambient temperature sensor
* **Humidity** (`%`) – Built-in relative humidity sensor
* **Illuminance** (`lm`) – Ambient light sensor
* **Motion** (`binary_sensor`) – Built-in presence/motion sensor
* **Wi-Fi Signal** (`%`, diagnostic) – Current Wi-Fi signal strength
* **Connectivity** (`binary_sensor`, diagnostic) – Cloud/Wi-Fi online status

### Installation and Configuration via Marketplace

1. Open **Marketplace** in Home Assistant.
2. Click in the top right corner on **Add through link**.
3. Enter the URL: `https://github.com/D3adruniti3/homewizard_display_cloud`
4. Click **Add**, find **HomeWizard Energy Display (Cloud)** in Marketplace, and click **Download**.
5. Restart Home Assistant when prompted.
6. Go to **Settings** → **Devices & Services** → **+ Add Integration**, search for **HomeWizard Energy Display (Cloud)**, and click it.
7. Enter the **Email** and **Password** of your HomeWizard Energy account.

---

## <img src="https://flagcdn.com/w40/be.png" width="36" alt="NL"> <img src="https://flagcdn.com/w40/nl.png" width="36" alt="NL"> Nederlands

Een onofficiële Home Assistant custom integratie om de ingebouwde sensoren van het **HomeWizard Energy Display** (`HWE-DSP`) uit te lezen via de HomeWizard Cloud WebSocket API.

> **Disclaimer:** Dit is een onafhankelijk community-project en is niet gelieerd aan, goedgekeurd door of ondersteund door HomeWizard B.V.

### Ondersteunde entiteiten

Na het instellen maakt de integratie voor elk HomeWizard Energy Display in je account een apparaat aan met de volgende entiteiten:

* **Temperatuur** (`°C`) – Ingebouwde omgevingstemperatuursensor
* **Luchtvochtigheid** (`%`) – Ingebouwde relatieve luchtvochtigheidssensor
* **Lichtsterkte** (`lm`) – Omgevingslichtsensor
* **Beweging** (`binary_sensor`) – Ingebouwde bewegings- en aanwezigheidssensor
* **Wi-Fi signaal** (`%`, diagnostisch) – Huidige Wi-Fi signaalsterkte
* **Verbinding** (`binary_sensor`, diagnostisch) – Online/offline status met de cloud

### Installatie en configuratie via Marketplace

1. Open **Marketplace** in Home Assistant.
2. Klik rechtsboven op **Add through link** (Toevoegen via link).
3. Vul de URL in: `https://github.com/D3adruniti3/homewizard_display_cloud`
4. Klik op **Toevoegen**, zoek naar **HomeWizard Energy Display (Cloud)** in de Marketplace en klik op **Downloaden**.
5. Herstart Home Assistant wanneer daarom wordt gevraagd.
6. Ga naar **Instellingen** → **Apparaten en diensten** → **+ Integratie toevoegen**, zoek op **HomeWizard Energy Display (Cloud)** en klik erop.
7. Vul het **e-mailadres** en **wachtwoord** van je HomeWizard Energy-account in.
