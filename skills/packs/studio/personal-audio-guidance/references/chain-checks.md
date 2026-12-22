# Checking the chain on a real device

Everything here only reads, except where it says "change". Report what was seen, and what could not be seen.

## Windows

```powershell
Get-PnpDevice -Class AudioEndpoint | Select-Object Status, FriendlyName
Get-CimInstance Win32_SoundDevice | Select-Object Name, Status
```

This lists what is **installed**. What is **playing** is in Settings → System → Sound, and in the player's own output setting. A virtual device (FxSound and similar) can sit between the app and the DAC.

Neutral baseline (change, with a yes):

1. Choose the real DAC as output.
2. Turn off audio enhancements and spatial sound.
3. Bypass FxSound, DTS and Realtek effects, player EQ and hardware EQ, except the one being tested.
4. Low gain, low volume, then play.

| Symptom | Look at |
|---|---|
| EQ does nothing | EQ installed on another output, or the app goes to a virtual device |
| Music sounds processed | A film preset is still on |
| Too loud or tiring | Gain and volume first, not a new amplifier |
| Dropouts | Effects off, another sample format, another cable, then the driver |
| Other programs go silent | The player uses exclusive mode. That is normal |

## Android with a USB DAC

```text
player → its own USB driver → USB-C data cable → DAC → headphone
```

1. Unlock the phone, plug in with a **data** cable, accept the permission.
2. The player shows the name of the DAC. In UAPP `Use USB DAC` is on.
3. DAC at low gain. Find out which volume control is active: phone, player, or the DAC's own.
4. Bit-perfect "when possible", EQ and resampling off.
5. The display while playing shows the real format. Trust that, not the setting.

With EQ: bit-perfect off, one EQ on, preamp lowered.

| Symptom | Try |
|---|---|
| Not found | Unlock, plug in again, permission, another cable, close other players |
| Clicks, dropouts | Larger USB buffer first, then the player's USB tweak. Leave the sample rate on automatic |
| A format doesn't play | Bit-perfect "when possible" instead of "always" |
| Stops with the screen off | Battery use of the player to "no restrictions" |
| Phone effect does nothing | The player's USB driver goes around it. Expected |

Is a phone effect working at all? Same track, same volume, switch only that one.

A short flexible cable protects the port; it doesn't change the sound. Charging at the same time needs a powered hub made for it.

The settings of the owned devices are in the vault, `oralita_md/audio/setup/`, and the map of UAPP's menus is in the skill `android-phone-automation`. Re-check both after a large app update.

Source for UAPP: https://extreamsd.com/index.php/products/usb-audio-player-pro
