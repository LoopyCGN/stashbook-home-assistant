# Stashbook for Home Assistant

[English](#english) · [Deutsch](#deutsch) · [Español](#español)

Connect a [self-hosted Stashbook server](https://github.com/LoopyCGN/stashbook) to Home Assistant. See **days of supply** and **total stock** for each profile. The integration reads the local status once a minute and never requests strain names, photos or prices.

**Requirements** · Stashbook 1.2.0 or later and Home Assistant 2026.12.2 or later. This community integration connects to an existing server. Install and update the server separately.

<!-- ha-marketplace:exclude-start -->
[![Open the Stashbook repository in Home Assistant Marketplace](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=LoopyCGN&repository=stashbook-home-assistant&category=integration)

## Installation

Open the link above or use **Settings → Marketplace → Add from link**. Connect GitHub if prompted. Enter `LoopyCGN/stashbook-home-assistant`, choose **Integration** if asked, then install. Restart Home Assistant if prompted.

For manual installation, extract the integration ZIP from [Releases](https://github.com/LoopyCGN/stashbook-home-assistant/releases/latest) next to `configuration.yaml`. Check for `custom_components/stashbook/manifest.json` and restart Home Assistant. Use one installation method at a time.
<!-- ha-marketplace:exclude-end -->

## English

1. In Stashbook, select the profile and go to **Settings → Data and security → REST API**. Create a dedicated **Status only** key. Copy it when it appears.
2. In Home Assistant, open **Settings → Devices & services → Add integration → Stashbook**. Enter a display name, the server's base URL (such as `https://stashbook.example.org`) and the key. Leave out `/api/v1/status`. Repeat with a separate key for each profile.
3. On the device page you can enable the four optional entities below. Set alert thresholds in Stashbook. For a notification, trigger an automation when **Low stock** changes from `off` to `on`.

| Entity | What it tells you | New setup |
| --- | --- | --- |
| Days of supply | Estimated whole days remaining. Unknown until an estimate is possible. | Enabled |
| Total stock | Remaining stock in grams. | Enabled |
| Strains with low stock | Number of nonempty strains at or below the weight threshold. | Optional |
| Low stock | At least one such strain remains. | Optional |
| Short supply | Estimated days are at or below the configured limit. | Optional |
| Out of stock | Total stock is zero. | Optional |

**Existing users** · Back up Home Assistant first. Keep your existing Stashbook configuration entry. Installing the integration over an earlier manual copy replaces the component files. Restart Home Assistant afterwards. The domain and entity identifiers are unchanged. Existing settings take precedence over the new defaults. To keep only two entities, disable the four optional ones after checking your automations.

**Connection and privacy** · Use a trusted HTTPS address reachable from Home Assistant. Redirects are rejected. Only use loopback if both services share the host network or the Stashbook port is published on that host and Home Assistant uses host networking. HTTP sends the key in clear text. Home Assistant stores the key and may record sensor history. Treat dashboards and backups as sensitive.

**Troubleshooting** · Unavailable sensors indicate a failed request. Check the URL, port and certificate. After key revocation, reauthenticate with a new key for the same profile. Before reporting [an issue](https://github.com/LoopyCGN/stashbook-home-assistant/issues), remove secrets and personal data. Include both versions and the installation method.

## Deutsch

Voraussetzungen sind ein laufender Stashbook-Server ab 1.2.0 und Home Assistant ab 2026.12.2.

<!-- ha-marketplace:exclude-start -->
Öffne den [Marketplace-Link](https://my.home-assistant.io/redirect/marketplace_repository/?owner=LoopyCGN&repository=stashbook-home-assistant&category=integration), verbinde bei Bedarf GitHub und installiere die Integration. Alternativ kannst du die ZIP aus den Releases neben `configuration.yaml` entpacken und Home Assistant neu starten.
<!-- ha-marketplace:exclude-end -->

1. Erstelle im gewünschten Stashbook-Profil unter **Einstellungen → Daten und Sicherheit → REST-API** einen eigenen Schlüssel mit **Nur Status**.
2. Wähle in Home Assistant **Einstellungen → Geräte & Dienste → Integration hinzufügen → Stashbook**. Gib Anzeigename, Basisadresse ohne API-Pfad und Schlüssel ein. Verwende im Netzwerk HTTPS mit einem vertrauenswürdigen Zertifikat.
3. **Reichweite** und **Gesamtbestand** sind bei neuen Einrichtungen aktiv. Auf der Geräteseite kannst du die Anzahl knapper Sorten und drei Warnungen ergänzen. Die Schwellen legst du in Stashbook fest.

Bei einem Update zuerst Home Assistant sichern und den bestehenden Eintrag behalten. Die bisherigen Entitäten bleiben erhalten. Nach dem Update Home Assistant neu starten. Bei einem Schlüsselwechsel dasselbe Profil verwenden. Schütze den gespeicherten Schlüssel, Verlauf und Sicherungen.

## Español

Necesitas un servidor Stashbook 1.2.0 o posterior y Home Assistant 2026.12.2 o posterior.

<!-- ha-marketplace:exclude-start -->
Abre el [enlace de Marketplace](https://my.home-assistant.io/redirect/marketplace_repository/?owner=LoopyCGN&repository=stashbook-home-assistant&category=integration), conecta GitHub si se solicita e instala la integración. También puedes descomprimir el ZIP de la versión publicada junto a `configuration.yaml` y reiniciar Home Assistant.
<!-- ha-marketplace:exclude-end -->

1. En el perfil deseado de Stashbook, abre **Ajustes → Datos y seguridad → API REST** y crea una clave de **Solo estado**.
2. En Home Assistant, abre **Ajustes → Dispositivos y servicios → Añadir integración → Stashbook**. Introduce el nombre, la dirección base sin la ruta de la API y la clave. En la red usa HTTPS con un certificado de confianza.
3. **Días de suministro** y **Existencias totales** están activos en las instalaciones nuevas. Puedes activar el recuento de variedades con pocas existencias y tres alertas en la página del dispositivo. Ajusta los umbrales en Stashbook.

Antes de actualizar, haz una copia de seguridad de Home Assistant y conserva la configuración existente. Reinicia Home Assistant después. Si cambias la clave, usa el mismo perfil. Protege la clave, el historial y las copias de seguridad.

[GPL-3.0-only](https://github.com/LoopyCGN/stashbook-home-assistant/blob/main/LICENSE) · [Stashbook](https://github.com/LoopyCGN/stashbook)
