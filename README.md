# Forager for Super nRF52840

PandaKB ZMK firmware for the [Forager split keyboard](https://github.com/carrefinho/forager) with a **NoLogo Super nRF52840 in the XIAO pin layout**. Use this branch when the boot drive is `NICENANO` and `INFO_UF2.TXT` reports `Board-ID: nRF52840-nicenano` and `SoftDevice: S140 version 6.1.1`. The board must physically have the XIAO pinout. For XIAO boards with S140 7.3.0, use [main](https://github.com/PandaKBLab/forager-zmk-module/tree/main).

## Download and flash

1. Open [the branch's firmware builds](https://github.com/PandaKBLab/forager-zmk-module/actions/workflows/build.yml?query=branch%3Asuper-nrf52840). Select a successful run for `super-nrf52840` and download the `firmware` artifact. Extract the ZIP.
2. Double-tap RESET on the left controller. Copy `forager-left-super-nrf52840.uf2` to the boot drive and let it restart. Repeat on the right with `forager-right-super-nrf52840.uf2`.
3. Connect the left half over USB to test typing or open [ZMK Studio](https://zmk.studio/). Studio is enabled on the left and opens without a keyboard unlock gesture. The right half connects to the left wirelessly.

`settings-reset-super-nrf52840.uf2` is a separate recovery image. Use it only to erase saved settings, including pairing information. Flash the matching left or right image again afterward.

## Build

Push to this branch or select **Actions → Build ZMK firmware → Run workflow**, then choose `super-nrf52840`. The build matrix is in [build.yaml](build.yaml). The `super_nrf52840_s140_v6` shield selects the application region from `0x26000` up to, but excluding, `0xAD000` for all three builds. The keyboard uses the XIAO GPIO mapping and the [RGB LED widget](https://github.com/caksoylar/zmk-rgbled-widget).

To use this module in a separate ZMK config, set the module's west revision to `super-nrf52840` and use the board, shields and Studio snippet from this branch's build matrix.
