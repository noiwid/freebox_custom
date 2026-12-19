"""Check covers against real Freebox Home data: python tests/test_cover.py <folder holding the repo as "freebox">."""

import asyncio
import base64
import sys
from types import SimpleNamespace
from unittest.mock import AsyncMock, MagicMock, patch

sys.path.insert(0, sys.argv[1])

from freebox import const, cover  # noqa: E402

GARAGE_ICON = "/resources/images/home/pictos/Porte_Garage_2.png"
SHUTTER_ICON = "/resources/images/home/pictos/volet_3.png"


def make_node(category, icon, position, flag=None):
    """Build a node as returned by the Freebox, flag being byte 50 of the state frame."""
    frame = bytearray(59)
    frame[50] = flag or 0
    state = "" if flag is None else base64.b64encode(bytes(frame)).decode()
    return {
        "id": 24,
        "label": "porte garage",
        "category": category,
        "show_endpoints": [
            {"id": 0, "ep_type": "slot", "name": "position_set", "value": position},
            {"id": 1, "ep_type": "slot", "name": "stop", "value": None},
            {"id": 3, "ep_type": "signal", "name": "position_set", "value": position},
            {"id": 4, "ep_type": "signal", "name": "state", "value": state},
        ],
        "type": {
            "icon": icon,
            "inherit": "node::ios",
            "endpoints": [
                {"id": 0, "ep_type": "slot", "name": "position_set"},
                {"id": 1, "ep_type": "slot", "name": "stop"},
                {"id": 2, "ep_type": "slot", "name": "position"},
                {"id": 3, "ep_type": "signal", "name": "position_set"},
                {"id": 4, "ep_type": "signal", "name": "state"},
            ],
        },
    }


def make_entity(node):
    """Return the entity the integration creates for the node, and its router."""
    assert node["category"] in const.HOME_COMPATIBLE_CATEGORIES
    router = MagicMock(home_devices={24: node}, mac="00:00:00:00:00:00")
    router.home = SimpleNamespace(set_home_endpoint_value=AsyncMock())
    added = []
    with patch("freebox.entity.dr.async_get_device_id_by_identifier"):
        cover.add_entities(router, added.extend, set())
    (entity,) = added
    entity.async_write_ha_state = MagicMock()
    return entity, router


def check(category, icon, device_class, freebox_open, freebox_closed):
    """Check state and commands of one kind of cover."""
    for position, flag, expected in (
        (freebox_open, None, 100),
        (freebox_closed, None, 0),
        # The state frame wins over the requested position
        (freebox_closed, 0x00, 100),
        (freebox_open, 0xC8, 0),
        (freebox_open, 0x64, 50),
    ):
        entity, _ = make_entity(make_node(category, icon, position, flag))
        assert entity.device_class == device_class
        assert entity.current_cover_position == expected, (category, position, flag)
        assert entity.is_closed is (expected == 0)

    entity, router = make_entity(make_node(category, icon, freebox_closed))
    send = router.home.set_home_endpoint_value
    asyncio.run(entity.async_open_cover())
    send.assert_awaited_with(24, 0, {"value": freebox_open})
    asyncio.run(entity.async_close_cover())
    send.assert_awaited_with(24, 0, {"value": freebox_closed})
    asyncio.run(entity.async_stop_cover())
    send.assert_awaited_with(24, 1, {"value": None})


check("opener", GARAGE_ICON, "garage", freebox_open=100, freebox_closed=0)
check("opener", "/resources/images/home/pictos/store.png", "awning", 0, 100)
check("shutter", SHUTTER_ICON, "shutter", freebox_open=0, freebox_closed=100)
print("OK")
