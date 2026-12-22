# Exercise pictures and clips

For form notes that are read on a phone at the gym. Two or three cues beside each picture.

## Source

GitHub repo `hasaneyldrm/exercises-dataset`: about 1,300 exercises with short GIFs. The media belongs to Gym Visual, so link, do not copy it into a public vault, and keep a "Sources" footer.

- Clip: `https://raw.githubusercontent.com/hasaneyldrm/exercises-dataset/main/` + the path in the table.
- Data: `data/exercises.json` has `id`, `name`, `equipment`, `target`, `gif_url`. It is about 17 MB: download it to scratch and query it, never read it into the chat.

## Find a clip

1. Search `name` by keyword. The first hit is often the wrong variant (one-arm, one-leg, 45 degrees), so list the candidates and choose.
2. Names differ: machines are "lever", leg press is "sled".
3. Check the link: `curl -s -o /dev/null -w "%{http_code} %{content_type}" -L --max-time 25 "<url>"` must say `200 image/…`.
4. Embed: `![form|200](<url>)`. It needs a connection at the gym.
5. Not found? Leave it out. Never invent a URL.

## Checked before (test again when used)

| Movement | Path |
|---|---|
| Barbell bench press | `videos/0025-EIeI8Vf.gif` |
| Standing barbell press | `videos/1456-wdRZISl.gif` |
| Back squat | `videos/1436-Gnfo4FM.gif` |
| Front squat | `videos/0042-zG0zs85.gif` |
| Deadlift | `videos/0032-ila4NZS.gif` |
| Incline dumbbell press | `videos/0314-ns0SIbU.gif` |
| Chest-supported row | `videos/0606-aaXr7ld.gif` |
| Seated cable row | `videos/0861-fUBheHs.gif` |
| Lat pulldown | `videos/2330-LEprlgG.gif` |
| Triceps pushdown | `videos/0241-gAwDzB3.gif` |
| Dumbbell curl | `videos/0294-NbVPDMW.gif` |
| Lateral raise | `videos/0334-DsgkuIt.gif` |
| Reverse lunge | `videos/0381-SSsBDwB.gif` |
| Leg press | `videos/0739-10Z2DXU.gif` |
| Calf raise, machine | `videos/0605-ykUOVze.gif` |
| Shoulder press, machine | `videos/0603-67n3r98.gif` |
| Chest press, machine | `videos/0577-T0yTjgW.gif` |
| Incline chest press, machine | `videos/1299-jHAnWmT.gif` |
| Seated row, machine | `videos/1350-7I6LNUG.gif` |
| Narrow-grip row, machine | `videos/0588-IGjKj1v.gif` |
| Leg curl, seated | `videos/0599-Zg3XY7P.gif` |
| Leg curl, lying | `videos/0586-17lJ1kr.gif` |
| Leg extension | `videos/0585-my33uHU.gif` |
| Calf press on the leg press | `videos/1391-ykHcWme.gif` |
| Hack squat | `videos/0743-Qa55kX1.gif` |
| Smith squat | `videos/0770-jFtipLl.gif` |
| Dead bug | `videos/0276-iny3m5y.gif` |
| Pallof press, band | `videos/0979-9pa4H5m.gif` |
| Side plank | `videos/0705-RKjH6Lt.gif` |
| Plank (ignore the twist) | `videos/0464-CosupLu.gif` |
| Incline push-up | `videos/0493-B1EVP9F.gif` |
| Diamond push-up | `videos/0283-soIB2rj.gif` |
| Goblet squat, kettlebell | `videos/0534-ZA8b5hc.gif` |
| Split squat, dumbbell | `videos/0410-qx4fgX7.gif` |
| Single-leg deadlift | `videos/1757-gKozT8X.gif` |
| One-arm row, kettlebell | `videos/0541-g9AsZ8P.gif` |
| One-arm floor press, kettlebell | `videos/1298-rg59QCH.gif` |
| Kettlebell swing | `videos/0549-UHJlbu3.gif` |
| Farmer's walk | `videos/2133-qPEzJjA.gif` |
| Calf raise, bodyweight | `videos/1490-6HmFgmx.gif` |
| Half sit-up | `videos/3202-iQ241UP.gif` |

**Not in the set:** face pull, band pull-apart, wall slide, bird dog, plain plank, plain push-up, wall sit, Bulgarian split squat by that name (use the dumbbell split squat and say to raise the back foot).

For anything else, use an image search and check the link the same way. Other sites' links break more often.
