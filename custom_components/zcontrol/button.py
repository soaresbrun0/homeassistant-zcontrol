"""Buttons for ZControl® integration."""

from collections.abc import Callable

from homeassistant.components.button import ButtonEntity
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant, callback
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.helpers.update_coordinator import CoordinatorEntity
from homeassistant.util import slugify

from .const import DOMAIN
from .coordinator import ZControlDataUpdateCoordinator


class ZControlButtonEntity(CoordinatorEntity[ZControlDataUpdateCoordinator], ButtonEntity):
    """Represents a ZControl® button."""

    def __init__(
        self,
        coordinator: ZControlDataUpdateCoordinator,
        name: str,
        press_action: Callable[[], None],
    ) -> None:
        """Initialize a ZControl® button entity."""
        super().__init__(coordinator)

        self._attr_device_info = coordinator.device_info
        self._attr_unique_id = slugify(f"{coordinator.device.device_id} {name}")
        self._attr_name = name
        self._press_action = press_action

    async def async_press(self) -> None:
        """Press the button."""
        await self.coordinator.hass.async_add_executor_job(self._press_action)


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback
) -> None:
    """Set up ZControl® buttons for the given config entry."""
    coordinator: ZControlDataUpdateCoordinator = hass.data[DOMAIN][entry.entry_id]
    async_add_entities(_create_basic_device_buttons(coordinator))


def _create_basic_device_buttons(
    coordinator: ZControlDataUpdateCoordinator
) -> list[ZControlButtonEntity]:
    device = coordinator.device
    return [
        ZControlButtonEntity(
            coordinator,
            "Run Self-Test",
            device.perform_self_test,
        ),
        ZControlButtonEntity(
            coordinator,
            "Silence Alarms",
            device.silence_alarms,
        ),
    ]
