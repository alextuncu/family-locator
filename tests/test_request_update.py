"""The "Ask for location now" button: wake a quiet phone's Home Assistant app on demand."""

from __future__ import annotations

from pytest_homeassistant_custom_component.common import MockConfigEntry, async_mock_service

from homeassistant.core import HomeAssistant
from homeassistant.setup import async_setup_component

from custom_components.family_locator.const import DOMAIN

CLIENT_ID = "https://example.com/app"


async def _setup(hass: HomeAssistant):
    assert await async_setup_component(hass, "http", {})
    entry = MockConfigEntry(domain=DOMAIN, data={})
    entry.add_to_hass(hass)
    assert await hass.config_entries.async_setup(entry.entry_id)
    await hass.async_block_till_done()
    fl = hass.data[DOMAIN]
    await hass.async_add_executor_job(fl.db.delete_member, "nana")
    return fl


async def _ask(hass, hass_ws_client, user, member):
    refresh = await hass.auth.async_create_refresh_token(user, CLIENT_ID)
    ws = await hass_ws_client(hass, hass.auth.async_create_access_token(refresh))
    await ws.send_json_auto_id({"type": "family_locator/request_update", "member": member})
    return await ws.receive_json()


async def test_ask_wakes_the_app_once_a_minute(hass, hass_ws_client, hass_admin_user):
    fl = await _setup(hass)
    m = await fl.async_add_member("Nana", person="person.nana")
    calls = async_mock_service(hass, "notify", "mobile_app_nana")
    fl._companion = lambda _m: ("mobile_app_nana", None, None, None)

    r = await _ask(hass, hass_ws_client, hass_admin_user, m["id"])
    assert r["result"] == {"via": ["app"], "cooldown": False}
    assert [(c.data["message"], c.data["data"]) for c in calls] == [
        ("request_location_update", {"ttl": 0, "priority": "high"})
    ]

    r = await _ask(hass, hass_ws_client, hass_admin_user, m["id"])
    assert r["result"] == {"via": [], "cooldown": True}
    assert len(calls) == 1


async def test_ask_without_any_way_to_reach_the_phone(hass, hass_ws_client, hass_admin_user):
    fl = await _setup(hass)
    m = await fl.async_add_member("Nana", person="person.nana")
    fl._companion = lambda _m: (None, None, None, None)

    r = await _ask(hass, hass_ws_client, hass_admin_user, m["id"])
    assert r["result"] == {"via": [], "cooldown": False}
