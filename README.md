# C5 Pickup Patch (tunneled)

Homing before a print: when X and Y are already homed, no head is on the carriage and all four are docked, C5_HOME_FOR_PRINT homes only Z instead of X, Y and Z again. In every other case OpenCreator's own homing runs. Head pickup is OpenCreator's own, not changed.

> **Disclaimer**
>
> This plugin is provided "as is", without warranty of any kind, express or implied. Whoever installs or uses it does so entirely at
> their own risk and under their own full responsibility. To the maximum extent permitted by law, the author accepts no
> liability of any kind for any damage, loss or injury, direct or indirect, to the printer, to prints, to property, to data or
> to people, arising from installing it, using it or not being able to use it. By installing it you accept these terms.

```sh
oc-plugin install https://github.com/pappicio/oc-tunneled-c5-pickup-patch
```

It is installed **on the SBC** and works in **tunneled mode**, where Klipper and Moonraker run on the SBC. In SoC mode they run on the printer: there the same is done by [oc-c5-pickup-patch](https://github.com/pappicio/oc-c5-pickup-patch). With both modes in use, install both.

## What it does

It changes one command, `C5_HOME_FOR_PRINT`, which the print start runs before the bed mesh and the first head.

| State when the command runs | Without the plugin | With the plugin |
|---|---|---|
| X and Y homed, no head on the carriage, all four heads in their docks | homes X, Y and Z | homes **only Z** |
| X or Y not homed | homes X, Y and Z | the same |
| A head is still on the carriage | puts it back in its dock, then homes Z | the same |
| A head is neither on the carriage nor in its dock | stops with an error | the same |

The last three are OpenCreator's own command, called as it is: when OpenCreator changes it, this plugin follows.

**What it does not do any more.** Until 1.2.0 this patch also replaced the whole sequence that picks up a head with a copy of an
older one. OpenCreator's sequence has gone on since: it tries again when a head stays in its dock, waits for the carriage to
settle before locking, applies the thermal Z correction to a head picked up during a print, and has the gentle tool change. The
copy took all of this away, so it is gone. The name of the plugin has stayed.

Nothing is written in Klipper's files: the command is replaced in memory when Klipper starts. In `klippy.log`:
`oc_c5_pickup_patch: C5_HOME_FOR_PRINT homes only Z when X and Y are homed`.

Needs the `creator5_toolchanger` object of OpenCreator's Klipper.

## What install does

- `oc-plugin` links `oc_c5_pickup_patch.py` into Klipper, and puts the link back at every start.
- Its section `[oc_c5_pickup_patch]` is in `config/oc_c5_pickup_patch.cfg`, linked into the Klipper config: nothing is written in `printer.cfg` or `my-printer.cfg`.
- Older versions had the section in `my-printer.cfg`: it is taken away from there, after a backup.
- Restarts Klipper.

Disabling or removing the plugin takes all of it away, and the printer works as before.

## What it installs or checks

The OpenCreator plugins work together, so installing or updating any of them checks that these are present on both
machines, and installs the missing ones:

| Machine | Plugin | What it is for |
|---|---|---|
| Creator 5 (SoC) | [api-server](https://github.com/pappicio/api-server) | dashboard of the Creator, SoC / tunneled switch, sync with the SBC |
| SBC | [oc-plugin manager for SBC](https://github.com/pappicio/oc-plugin-manager-for-SBC-) | `oc-plugin` on the SBC: installs and starts its plugins |
| SBC | [oc-tunneled-mode-monitor](https://github.com/pappicio/oc-tunneled-mode-monitor) | dashboard of the SBC, SoC / tunneled switch, sync with the Creator |

The two machines find each other with OpenCreator's own link ([oc-plugin link](https://opencreatorcfw.github.io/cfw/rpi-klipper/link/)): mDNS is not needed any more. The plugins opencreator-mdns and oc-tunneled-mdns are removed when all the plugins on both machines are up to date.

For itself, this plugin also installs or checks:

- its section, in its own Klipper config

- **At install** it asks the IP address of the Creator (suggested when the two are linked), user `[opencreator]`,
  SSH port `[22]` and password.
- What is already there is updated only when its repository has a newer version; its settings stay. The password goes to `ssh` only and is not stored.
- **An update** asks for the other machine only if something is missing there or too old.
- If the other machine is off or the password is wrong, this plugin is installed all the same.
- During a print nothing of this is installed. To run the check later, from the plugin folder: `sh scripts/oc-peer.sh`
- **Uninstalling** removes only this plugin, never the ones in the table.
