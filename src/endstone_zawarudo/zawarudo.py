from endstone.event import PlayerJoinEvent, PlayerQuitEvent, event_handler
from endstone.plugin import Plugin

class ZaWarudo(Plugin):

    api_version = "0.10"
    last_time = 0

    def on_load(self) -> None:
        self.logger.info("ZaWarudo plugin has been loaded.")

    def on_enable(self) -> None:
        self.logger.info("ZaWarudo plugin has been enabled.")
        self.set_daylight_cycle(False)

    def on_disable(self) -> None:
        self.logger.info("ZaWarudo plugin has been disabled.")

    def set_daylight_cycle(self, enable: bool) -> None:
        value = "true" if enable else "false"
        self.server.dispatch_command(self.server.command_sender, f"gamerule doDaylightCycle {value}")
        self.logger.info(f"Daylight cycle set to {'enabled' if enable else 'disabled'}.")

    @event_handler
    def on_join(self, event: PlayerJoinEvent) -> None:
        self.set_daylight_cycle(True)

    @event_handler
    def on_leave(self, event: PlayerQuitEvent) -> None:
        if len(self.server.online_players) <= 1:
            self.set_daylight_cycle(False)
