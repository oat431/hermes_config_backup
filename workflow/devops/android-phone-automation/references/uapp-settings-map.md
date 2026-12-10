# UAPP (com.extreamsd.usbaudioplayerpro) settings map

Verified on v7.1.3.4, Redmi Note 14 Pro+ landscape (display 2712x1220). UI text nodes are reliable (`uiautomator dump`); only the ToneBoosters EQ overlay is custom-drawn.

## Navigation

- Drawer: toolbar "Options" button bounds [0,154][168,298] -> tap (84,226); drawer scrolls vertically; "Settings" is at the BOTTOM (2-3 swipes up).
- Settings = one long scrolling list of category rows; tapping a category opens a sub-panel; keyevent 4 (BACK) returns to the list.
- Categories: Internal audio driver, System, Network, MQA, Internal HiRes audio, Android audio, USB audio, User interface, Playback, Library, Volume, Last.FM, USB audio tweaks.
- Audio hub / EQ entry: bottom-nav "Volume" button [1626,1088][2169,1208] -> volume slider + EQ / Parametric EQ / MorphIt launch cards (CardView clickable [24,743][880,854] etc., labels themselves clickable=false).
- Multi-value settings open a radio dialog (Off/On/When possible style); the selected row has CheckedTextView checked=true. Dismiss with keyevent 4 ("ยกเลิก" = Cancel, rightmost button).

## Setting locations (audited 2026-12)

| Setting | Where | Values seen |
|---|---|---|
| Use USB DAC | USB audio tweaks panel (checkbox) | On = first row |
| USB tweak 1-3, root tweak, Force 1 packet | USB audio tweaks panel | all toggles |
| Bit perfect mode | USB audio panel (radio dialog) | Off / On / When possible |
| Upsample (resampler) | USB audio panel (checkbox) | Off = baseline |
| DSD mode / High quality DSD conversion | USB audio panel | DSD-to-PCM default; checkbox |
| Limit sample rate | USB audio panel (radio dialog) | No limit / 44.1 / 48 / 88.2 / 96 kHz |
| USB Volume control | Volume category (radio dialog) | None / Software / Hardware (if available) |
| Android sample rate | Android audio category (radio dialog) | Fixed 44100Hz / Device native / Variable rate |
| Internal audio driver | top of Settings (radio dialog) | Standard Android / HiRes Direct |

## Pitfalls discovered

- Tapping EQ/Parametric EQ/MorphIt while bit-perfect playback is engaged only flashes a "Bit perfect mode!" toast (DSP bypassed; EQ will not open). This toast doubles as the proof that bit-perfect is active — good passive verification of the audio path.
- Playback status readout lives in the mini-player frequency text: "USB DAC: 44.1kHz" (USB path) vs "Direct: ..." — plus "FLAC: 44.1kHz 24bit" source info in the same line.
- Drawer and settings-list scroll positions persist between visits; re-scroll and re-locate by text before tapping.
- Portrait layout offsets checkboxes from their row labels (checkbox centers sit 100-200px below the label y-range). Map toggles to rows by ORDER (nth checkbox = nth row), not by y-overlap.
- TIDAL streaming quality lives in the toolbar "Quality" button (content-desc="Quality", top-right): dialog with WiFi + Cellular groups (Automatic/Low/High/Lossless/HiRes lossless); dismiss with "ยกเลิก" (Cancel) to avoid changing.
- Going BACK past the settings list lands on the main TIDAL screen; the loop "back until panel name found" should stop at the first match, never press extra BACKs.