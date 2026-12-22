---
name: personal-audio-guidance
description: "Use when choosing, setting up or fixing headphones, IEMs, DACs, EQ, Bluetooth audio, speakers, or judging an audio purchase or claim."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [audio, headphones, iem, dac, eq, bluetooth, buying]
    related_skills: [android-phone-automation, web-research]
---

# Personal Audio Guidance

Better sound for the least money, starting from what is owned. The best result is often a different eartip and one setting.

**Not here:** music servers (`operator`), room building work, and the phone itself (`android-phone-automation` drives it, only when asked).

## Start

1. **Read the gear and setup notes** the map points to. The owned gear is the lab.
2. **Name the goal:** bass, harshness, detail, loudness, noise, comfort, isolation, or convenience. Ask only if two goals would give different advice.
3. **Write the chain down:**

```text
app → system sound path → effects or EQ → DAC and amplifier → connector → headphone → ear
```

4. **Installed is not active.** Find out which output is really playing. Checks for Windows and Android: `references/chain-checks.md`.

## Problem or taste?

| Technical problem: fix it | Taste: tune it |
|---|---|
| Too quiet, clipping, hiss, dropouts, one side louder, wrong output | More bass, softer treble, wider stage |

Don't buy a DAC for a taste question, and don't use EQ for a loose seal.

## Order of improvements

1. Right output, no doubled effects.
2. **Fit and seal.** Weak bass is a tip problem until shown otherwise.
3. EQ: free and reversible.
4. The headphone or IEM itself: this is where the sound comes from.
5. DAC or amplifier: only for a proven need, such as noise, too little volume, or missing connection.
6. Expensive things last, after hearing them.

Every piece of advice says **what changes, why, what it won't change, and the cheapest test that can be undone.**

## Rules of the chain

- **One effect at a time.** Phone sound effects, player EQ, system EQ and hardware EQ add up. Start with all off.
- **Connector is not circuit.** A 4.4 mm plug alone doesn't make sound balanced, and an adapter can't. Never join a balanced output to a shared ground: it can damage the amplifier. Without documentation for that exact adapter, use the 3.5 mm output.
- **Power:** impedance and sensitivity decide whether a source is enough. Sensitive IEMs need low gain. "More power" is not more detail.
- **Windows and Android are separate.** EQ on the PC does nothing on the phone. A player with its own USB driver goes around the phone's effects and its volume.
- **Bit-perfect and EQ exclude each other.** Bit-perfect is a route, not a better sound.
- **Wired and Bluetooth are two devices** for a headphone that does both. Write two setups.
- **True wireless earbuds are a complete chain.** No external DAC can help them. Fit, firmware, their own app, then one EQ.
- **Bluetooth:** stable first. The codec in the advertisement is not the one in use; look at the live connection. Multipoint off while comparing.
- **USB-C earphones** carry their own DAC. An external one can't be put in between.

## EQ

1. Flat profile first, for a few days.
2. Cut before boosting. After a boost, lower the preamp by at least as much, or it clips.
3. Steps of 1 to 2 dB. Compare **at the same loudness**: louder always seems better.
4. Listen for 20 to 30 minutes before judging.
5. Measured presets (AutoEq, oratory1990) name their target and the measuring rig. They are a starting point; the ear and the seal are different for everybody.
6. Never write down EQ values that were not read from the real page or file. If the page can't be opened, suggest a listening test instead.

Tools: Equalizer APO with Peace on Windows; the player's own EQ or Wavelet on Android.

## Buying

Ask in this order: which problem, which budget in baht, which use (commute, desk, home, travel), what is owned already?

- [ ] The owned gear can't do it, and a cheap test showed that.
- [ ] The rest of the chain doesn't hold it back.
- [ ] Measurements checked: Audio Science Review, Crinacle, squig.link, oratory1990.
- [ ] Thai price from today, with shop and warranty: official distributor, Shopee, Lazada, local dealer. Grey import is named as such. `web-research` for this; an unchecked price is marked "not checked".
- [ ] Chinese brands looked at too (Moondrop, Truthear, 7Hz, Letshuoer, Kefine): often the best value here.
- [ ] Audition before anything expensive.
- [ ] "What do the next 1,000 baht buy?" has an answer.

Above **10,000 baht**, the budget question goes to `praeceptor` before the purchase. **"Don't buy anything" is a full answer.** Never order or pay.

## Claims that don't hold

| Claim | Answer |
|---|---|
| Special USB cables, cable burn-in, audiophile fuses | No plausible effect on sound |
| Power conditioners for headphones | Rarely; first find out if there is noise at all |
| Silver or exotic wire | No audible difference at normal lengths. Comfort and the right plug do matter |
| Higher sample rates always sound better | 16 bit at 44.1 kHz covers hearing. A better master is what one hears |
| MQA | Don't buy for it |
| Burn-in of drivers | Small if any; mostly the ear gets used to it |

If somebody still likes the thing and knows what they pay for, that is fine. Say it once, kindly.

## Hearing

- Start at low gain and low volume, always, and put the headphone on after the sound has started.
- WHO guide for adults: about **80 dB for up to 40 hours a week**; every 3 dB more halves the time.
- Noise cancelling protects hearing, because the music can stay quieter.
- Ringing, dullness after listening, or pain: stop, and rest the ears. **Sudden hearing loss in one ear is urgent: see a doctor the same day.** Hand over to `selfhood`.

## Other areas, short

| Area | Main points |
|---|---|
| Desk speakers | Triangle with the ears, tweeter at ear height, away from the wall; then a subwoofer |
| Room | Carpet, curtains and shelves before foam |
| Home cinema | A good stereo pair often beats a cheap bar. Atmos needs speakers above or bouncing off the ceiling |
| Streaming | From about 256 kbit/s most people can't hear a difference; choose by catalogue and app |

## Answer format

Verdict in one or two sentences, a table of settings to copy, why, what to do if it doesn't work, and what **not** to buy yet. Facts from the maker, independent measurements, and impressions are kept apart.

## Notes in the vault

Setups and lessons go to `oralita_md/audio/`: `setup/` for one device, `knowledge/` for a concept. Form: `references/note-form.md`. Read the neighbours first and add the new note to the index.

## Done when

- [ ] Real chain and active output known, or marked as not checked.
- [ ] Problem and taste kept apart.
- [ ] A free test comes before a purchase.
- [ ] Prices and specifications have a source and a date.
