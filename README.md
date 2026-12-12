# Family Locator for Home Assistant

**A private family locator that runs on your own Home Assistant.** See where everyone is, follow a drive live, look back at trips, get alerts when someone arrives or leaves, and get an "Are you OK?" check after a sudden stop. Your family's locations are end-to-end encrypted and stored only in your home. There's no Family Locator company, account or subscription.

Free and open source. Works with **iPhone and Android** through the free [OwnTracks](https://owntracks.org) app.

<p align="center">
  <img src="images/hero.jpg" width="49%" alt="Family Locator overview">
  <img src="images/security.jpg" width="49%" alt="Family Locator security">
</p>

> The family, town and map in every screenshot are made up for the demo.

---

## What it does

| | |
|---|---|
| 📍 **Live family map** | Everyone on one map (street, satellite or 3D) with their place, speed and phone battery. Each pin shows their status, like "Driving · 45 mph" or "School · 20 min". |
| 🚗 **Driving and walking** | Shows "Driving" or "Walking" while someone is moving, then the place name when they arrive. |
| 🛣️ **Real drive time home** | Distance and time home **by road**, never a straight line. |
| 🧭 **Trips** | Every trip is logged with start, end, miles, time, average and top speed. Trip lines follow the real roads. |
| 🌲 **Off-road aware** | Leave the road on an ATV or a trail and the line follows exactly where you went instead of jumping to the nearest road. |
| 📶 **No-signal gaps filled in** | The phone saves its path while it has no signal and sends it later. The map draws that stretch as a dotted line. |
| 🪫 **"No signal" vs "Phone dead"** | If a phone goes quiet, Family Locator checks on it. It tells you whether the phone lost signal or the battery died, using the last battery reading. |
| 🔔 **Smart alerts** | "Tell me when Mia gets home", "when Grandma leaves her house", or "if Leo isn't at school by 8:00 on weekdays". Alerts skip weeks when that person is somewhere else. |
| 🆘 **Crash check** | After a sudden stop from driving speed, the phone sounds an alarm and asks "Are you OK?". If nobody answers in 60 seconds, the family is alerted with the location. |
| 👶 **Kid accounts** | Kids are tracked but can't change settings or receive the parents' safety alerts. |
| 🔐 **Permissions per login** | Choose who each login can see, whether they see trip history, and whether they can follow someone live. |
| 🔗 **2-minute setup** | Send a one-time link. They install OwnTracks and tap Connect. |
| 🔒 **End-to-end encrypted** | Each location is encrypted on the phone and can only be unlocked by your Home Assistant. |

<p align="center">
  <img src="images/live.jpg" width="32%" alt="Follow a drive live">
  <img src="images/accuracy.jpg" width="32%" alt="Accurate trips">
  <img src="images/alerts.jpg" width="32%" alt="Smart alerts">
</p>
<p align="center">
  <img src="images/crash.jpg" width="32%" alt="Crash check">
  <img src="images/setup.jpg" width="32%" alt="Easy setup">
  <img src="images/security.jpg" width="32%" alt="Security">
</p>

## How private is it?

- **Your location history is stored only on your own Home Assistant**, in a small database in your config folder. It's deleted automatically after 90 days (you can change that).
- **End-to-end encryption.** Each location is encrypted on the phone (libsodium secretbox, XSalsa20-Poly1305) before it leaves. The relay in the middle (Home Assistant Cloud or Cloudflare) only passes along scrambled data it can't read.
- **The key never goes through a server.** It travels in the part of the setup link after `#`, which browsers never send anywhere. Every new setup link gets a new key.
- **No downgrades.** Once a phone sends encrypted data, unencrypted messages in its name are refused.
- **Each phone has its own secret address.** Setup links work once and expire after 24 hours. "New phone" cuts off the old phone instantly.
- **No router ports to open.** Phones reach your home over HTTPS through Home Assistant Cloud or a Cloudflare Tunnel.
- **No ads, no tracking and nothing sold.** The code is open for anyone to check.

The full details, including which free map services see which coordinates, are in **[SECURITY.md](SECURITY.md)**.

## How accurate is it?

- **While driving:** the phone sends a GPS fix every few seconds (OwnTracks "Move" mode). Speed, heading and the trip line update live.
- **While parked:** it switches to a battery-saving mode and only reports when the phone moves.
- **Switching modes is automatic.** Leaving a saved place or picking up speed turns live tracking on. Stopping for a few minutes turns it off. When you follow someone on the map, their phone goes live for 15 minutes.
- **Trips are matched to real roads**, except where nobody drives on a road (off-road, trails, shortcuts across a field).
- **iPhone and Android use the same accuracy settings.**

GPS is only as good as the phone's view of the sky. Inside buildings, a location can be off by 20–100 m.

---

## What you need

1. **Home Assistant 2025.1 or newer.**
2. **A way for phones to reach your Home Assistant from outside your home.** You need one of these:
   - **Home Assistant Cloud (Nabu Casa).** This is the easiest: Family Locator uses it automatically. Phones talk to it through private, random cloud addresses.
   - **A Cloudflare Tunnel** (free) with your own domain.
   - **Tailscale** (free VPN) using its secure ts.net address.

   Step-by-step guides for all three: **[docs/remote-access.md](docs/remote-access.md)**.

   Family Locator refuses to install without one of these, because phones couldn't send locations otherwise.
3. **The free OwnTracks app** on every phone you want to track ([iPhone](https://apps.apple.com/app/owntracks/id692424691), [Android](https://play.google.com/store/apps/details?id=org.owntracks.android)).
4. **Recommended:** the **Home Assistant app** on each parent's phone, for alerts and the crash check. On every tracked phone, it also lets Family Locator check whether a quiet phone is still on.

## Install

### With HACS (recommended)

1. In HACS, open the ⋮ menu → **Custom repositories**.
2. Add `https://github.com/hurrell87/family-locator` with type **Integration**.
3. Search for **Family Locator**, install it, then **restart Home Assistant**.
4. Go to **Settings → Devices & services → Add integration → Family Locator**.

### By hand

1. Download this repository, then copy the `custom_components/family_locator` folder into your Home Assistant `config/custom_components/` folder.
2. Restart Home Assistant.
3. Go to **Settings → Devices & services → Add integration → Family Locator**.

### Add the map to a dashboard

The map card is included and loads by itself. Edit a dashboard, then **Add card → Manual**, and paste:

```yaml
type: custom:people-map-card
```

For a phone-sized full-screen map, put it on its own dashboard view with the **Panel** layout. You can also set these options:

```yaml
type: custom:people-map-card
title: Family Locator   # header text
hours: 24               # how much trip history to show at first (24, 72 or 168)
map_mode: sat           # map, sat or 3d (the app remembers the last choice)
on_person_tap: follow   # follow (default): jump to them and follow live; trail: show all their trips at once
map_only: false         # true: just the map, full screen (great on a phone); admins keep a full card elsewhere
layout: auto            # auto: map on top with lists underneath when the card is narrower than 700 px,
                        #   side by side when wider; or stacked / side to always use one
units: auto             # auto (follows Home Assistant), metric (km/h, km) or imperial (mph, miles)
language: auto          # auto (each user's Home Assistant language) or de, es, fr, it, nl, pt, pl, sv, da, nb, fi, cs, en
exclude:                # people never shown on this card
  - person.mqtt
trackers:               # other trackers to show on the map, e.g. Traccar or a car tracker
  - device_tracker.car
```

Tapping a person (or their pin) zooms to where they are right now and follows them live. Their trips are listed beside
the map; tap one to see it on the map, and close it to go back to following them.

**Only people with a phone are shown.** Home Assistant makes a person for every login, including wall displays and
logins for MQTT or other apps. Anyone without a phone (no device tracker) is left off automatically. To hide someone
else, tap them as an admin and choose **Hide from map**. They're hidden for everyone; you can bring them back
from **Hidden from the map** at the bottom of the People list.

**Other trackers (Traccar, a car tracker, the Home Assistant app):** anyone with a Home Assistant person shows on the map using whatever trackers are assigned to that person under **Settings → People**, so a Traccar tracker works if you add it there. To show a tracker that isn't a person, like a car, list it under `trackers:`. Family Locator's own features (live mode, encryption, crash check, "No signal" vs "Phone dead") need a phone set up with a Family Locator link.

## Add your family

Full walkthrough with screenshots: **[docs/adding-family.md](docs/adding-family.md)**.

1. On the map, scroll to **Phones** and tap **Add person**. Type their name, pick their Home Assistant person (optional), and tick **Kid** if it's a child.
2. Tap **Share…** or **Copy link** and send it to that person privately, for example by text.
3. On their phone they open the link, install OwnTracks, then tap **Connect my phone** → **Import**.
   - **Android:** in OwnTracks, first turn on ☰ → Preferences → Remote Control → **Allow external configuration**.
   - **iPhone:** in OwnTracks, first tap **ⓘ** on the map → **Settings** → **Remote Control** → turn on **Allow external configuration** → **Continue**.
4. Allow location **all the time** with **precise location** on. The setup page shows the exact taps for iPhone and Android.

When it's connected, the Phones list shows **Live** or **Online · 🔒 encrypted**.

Got a new phone? Tap **New phone** next to the person and send them the fresh link. The old phone stops working right away.

### iPhones: Find My as a backup

OwnTracks stops if someone swipes it closed. Tick **Also use Find My as a backup (iPhone)** when adding them (or
Phones → the person → **Add Find My backup**): they sign in to their own Apple Account on their setup link, and if
OwnTracks ever stops, Find My keeps them on the map and they're reminded to open it. You never see their Apple
password. Details and trade-offs: **[docs/find-my.md](docs/find-my.md)**.

### When a dot looks stuck: Ask for location now

In **Phones**, tap the person, then **Ask for location now** (admins only, once a minute per person). Family Locator
sends the Home Assistant app on that phone a `request_location_update` command, and the new position shows up on the
map within seconds. If the person is also set up with Find My, an iPhone fix is requested as well. OwnTracks can't be
asked from outside, so a phone with neither the Home Assistant app nor Find My gets a message saying so.

For the Home Assistant app to answer, **on that phone**:
- the app is linked to the person (Settings → People) and Home Assistant has a `notify.mobile_app_<phone>` service;
- Android: **Settings → Companion app → Manage sensors → Location sensors → Background location** is on, the app has
  **Allow all the time** and **Use precise location**, and battery use is **Unrestricted**. With only approximate
  location the phone reports about 100 m accuracy and may ignore the request;
- iPhone: **Always** location access and Background App Refresh on;
- the app can receive push notifications (the request arrives as a silent notification).

### Someone who won't install OwnTracks

They can be located by a tracker Home Assistant already has instead: **Google Maps location sharing**, the
**Home Assistant app**, or another GPS tracker on their person. When adding them, pick their profile and choose the
tracker under **How to find them**. For someone already on the map, tap them in **Phones** → **Change source**.
Family Locator first shows what they give up: no encryption on the phone, rougher trips, no crash check.
Setup steps and a comparison: **[docs/google-maps.md](docs/google-maps.md)**.

This option comes from **Family Map** by [@woody4165](https://github.com/woody4165).

## On your phone

Home Assistant's phone apps can't show a live map as a home-screen widget, but you can get close:

- **One tap to the map.** Make a dashboard page with just `type: custom:people-map-card` and `map_only: true`, using the **Panel** layout.
  - **Android:** Home Assistant app → Settings → Companion app → **Manage shortcuts** → Dashboard, enter that page's path (for example `/family-map/0`), then **pin** it to your home screen.
  - **iPhone:** add the Home Assistant **Open Page** widget and pick that page.
- **Everyone's status on your home screen.** Each person has a `sensor.family_locator_<name>_status` with plain words like "At School since 3:15 PM", "Driving" or "No signal". Add it to the Home Assistant **Entities** or **Sensors** widget (iPhone) or the **Entity State** widget (Android).

## Who can see what

Admins always see everything. For anyone else with a Home Assistant login, tap them on the map and choose
**Permissions**: pick who they can see, whether they see trip history (everyone's, only their own, or none) and
whether they can follow someone live.

**Wall displays and tablets:** a login without a phone (a wall display, a kitchen tablet, a login made for MQTT)
is never shown on the map or in the People list, and it sees everything by default, like an admin, without being
able to change anything. To limit one, use **Phones → Permissions for wall displays and other logins**. Details and limits are in [SECURITY.md](SECURITY.md#permissions-for-each-login).

## Saved places and alerts

- **Saved places:** tap **Add place** on the map, or use any Home Assistant zone. Phones get your saved places when they connect, so arrivals and departures are detected right on the phone.
- **Alerts:** tap **New alert**. Choose who, what (arrives at, leaves, or hasn't left or arrived by a time), the place, the days, and which phones get notified. Alerts are saved as normal Home Assistant automations, so you can pause or delete them from the map.

## Crash check

See **[docs/crash-detection.md](docs/crash-detection.md)** for how it decides and how to test it.

In short: if a phone goes from **25+ mph to almost stopped within about 6 seconds** with a strong slowdown (around 0.9 g), and is still stopped a minute later, that phone gets a loud alarm and a spoken "Are you OK?". It works even on silent (iPhone needs Critical Alerts allowed for the Home Assistant app). Traffic jams, normal hard braking, dropped phones and bad GPS don't set it off.

If nobody taps **I'm OK** within 60 seconds, the other adults get an alert with the location. **Need help** alerts them immediately.

To test it on one phone (nobody else is alerted): **Developer tools → Actions** → `family_locator.test_crash_alert` with `member: <their id>`.

> ⚠️ The crash check is a helpful extra, not an emergency service. It depends on the phone's GPS, battery and signal. Always call emergency services directly in an emergency.

## Settings

**Settings → Devices & services → Family Locator → Configure:**
- **Keep location history for (days):** default 90.
- **Switch phones to live tracking above this speed (mph).**

**Actions** you can use in your own automations:
- `family_locator.watch`: put someone's phone in live mode for a number of minutes.
- `family_locator.test_crash_alert`: send a test crash check to one phone only.

Both are admin-only when a person runs them from the dashboard; automations and scripts can always use them.

Each person also gets a `device_tracker.family_locator_<name>` entity (with status, speed, battery, drive time home and more), a phone battery sensor and a status sensor (`sensor.family_locator_<name>_status`). You can use them anywhere in Home Assistant.

Speeds and distances follow your Home Assistant unit system (**Settings → System → General**), so metric homes see km/h and km.

## Troubleshooting

See **[docs/troubleshooting.md](docs/troubleshooting.md)**. The most common fixes:

- **Android says "External configuration loading is disabled":** turn on OwnTracks → Preferences → Remote Control → Allow external configuration, then tap the link again.
- **Someone jumps between two spots on the map:** they still have a second tracker, usually the Home Assistant app's location sharing. Turn off that app's location sensors, or remove that tracker from their Home Assistant person.
- **iPhone updates are slow:** don't swipe OwnTracks closed, keep Background App Refresh on, and avoid Low Power Mode.

## Map services used

The map library (MapLibre) ships with the integration. The map uses free public services: Esri and OpenFreeMap map tiles, OpenStreetMap Nominatim for street names, and OSRM for road matching and drive times. They receive coordinates but no names. Please use them fairly. Details are in [SECURITY.md](SECURITY.md).

## Credits

- **Per-person location sources** (Google Maps location sharing and the Home Assistant app as alternatives to
  OwnTracks) come from **Family Map** by [@woody4165](https://github.com/woody4165), a project derived from
  Family Locator. Thank you for the idea, the approach and the collaboration!
- Thanks to everyone who reported issues and suggested features: @iacsha, @rainman149, @HQOFIQ, @whistleon,
  @richsimpson, @xgfreon and more.

## License

[MIT](LICENSE). Free to use, change and share.

---

## Support this project

Family Locator is free and always will be. **If you'd like to support this project, that would be wonderful.** If not, I'd still love to hear how it works for you, and please let me know if you have any problems by opening an [issue](https://github.com/hurrell87/family-locator/issues). Thank you! 🙏

<p align="center">
  <a href="https://www.paypal.me/sjock2006"><img src="https://img.shields.io/badge/Support%20on-PayPal-00457C?style=for-the-badge&logo=paypal&logoColor=white" alt="Support on PayPal"></a>
</p>
