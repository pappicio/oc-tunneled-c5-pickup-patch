# OpenCreator C5 Pickup Patch

Tunneled only: runtime patch of the Creator 5 toolchanger (tool pickup and C5_HOME_FOR_PRINT).

**Tunneled mode only** (`"tunneled": true`, `"soc": false` in `opencreator-plugin.json`): it runs on the SBC that hosts Klipper and Moonraker.

Loads as a Klipper extra (`[oc_c5_pickup_patch]`) and, on `klippy:connect`, replaces the toolchanger's `_pickup` and `C5_HOME_FOR_PRINT`.

## What install does
- Links `oc_c5_pickup_patch.py` into `~/klipper/klippy/extras/` and hides it from git status (`.git/info/exclude`).
- Adds a `klipper.service` drop-in (`oc-c5-pickup-patch.conf`) that restores the link at every start, in case an update removed it.
- Adds an empty `[oc_c5_pickup_patch]` section to `~/printer_data/config/my-printer.cfg` and makes sure `[include my-printer.cfg]` is in `printer.cfg`. Files are backed up before any change.
- Restarts `klipper`.

Uninstall reverses exactly that (the shared `[include my-printer.cfg]` line stays).

Needs the `creator5_toolchanger` Klipper object (klipper-c5). If the old combined `oc_c5_patches` is installed, uninstall it first: the installer refuses otherwise.

All paths come from the installing user's `$HOME`. Set `OC_NO_RESTART=1` to skip the service restart.
