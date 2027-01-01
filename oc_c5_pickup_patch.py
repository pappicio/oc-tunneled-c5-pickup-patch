"""C5_HOME_FOR_PRINT without homing X and Y a second time.

OpenCreator's own command homes X, Y and Z every time. Here, when no head is on the carriage, the four heads are in their docks
and X and Y are already homed, only Z is homed. In every other case OpenCreator's own command runs, unchanged."""
import logging


class C5PickupPatch:

    def __init__(self, config):
        self.printer = config.get_printer()
        self.toolchanger = self.original = None
        self.printer.register_event_handler("klippy:connect", self._patch)

    def _patch(self):
        self.toolchanger = self.printer.lookup_object('creator5_toolchanger')
        self.original = self.toolchanger.cmd_home_for_print
        gcode = self.printer.lookup_object('gcode')
        desc = gcode.gcode_help.get('C5_HOME_FOR_PRINT')
        gcode.register_command('C5_HOME_FOR_PRINT', None)
        gcode.register_command('C5_HOME_FOR_PRINT', self.cmd_home_for_print, desc=desc)
        logging.info("oc_c5_pickup_patch: C5_HOME_FOR_PRINT homes only Z when X and Y are homed")

    def cmd_home_for_print(self, gcmd):
        toolhead = self.printer.lookup_object('toolhead')
        homed = toolhead.get_status(self.printer.get_reactor().monotonic()).get('homed_axes', '')
        if 'x' in homed and 'y' in homed:
            dock, _grab, attached = self.toolchanger._preflight(gcmd, axes='')
            if attached is None and all(dock):
                logging.info("oc_c5_pickup_patch: X and Y already homed, G28 Z")
                self.toolchanger._run('G28 Z')
                return
        self.original(gcmd)


def load_config(config):
    return C5PickupPatch(config)
