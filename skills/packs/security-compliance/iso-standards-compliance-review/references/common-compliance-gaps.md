# Common gaps, and which edition is current

## Gaps that keep coming back

The vault's templates in `VAULTS_ROOT/document_template/` already have a block for most of these. Copy from there.

| Gap | Standard | Ready-made block |
|---|---|---|
| Requirements without acceptance criteria | 29148 | The kit's `SRS-NN` |
| Nobody named who decides on changes (CCB) | 828 | `19_Configuration_Management/SCMP.md` §7 |
| Baselines not defined | 828 | `SCMP.md` §8 |
| No release and delivery part | 828 | `SCMP.md` §10 |
| No criteria for stopping and resuming tests | 29119-3 | `13_Testing_and_Verification/Test-Plan.md` §6 |
| No staff and training | 29119-3 | `Test-Plan.md` §7 |
| No integrity level | 1012 | `18_Quality_Assurance/VandV-Plan.md` §2, see below |
| Independence missing | 1012, 730 | `VandV-Plan.md` §3, `SQAP.md` §2 |
| No handling of deviations | 1012 | `VandV-Plan.md` §7 |
| Suppliers and records missing | 730 | `SQAP.md` §8 and §9 |
| 4+1 views presented as "42010 compliant" | 42010 | Add stakeholders, their concerns, and which view answers which |

### ⚠️ Integrity levels: 4 is the highest

In IEEE 1012, **level 4 is the most severe** and level 1 the least. An earlier version of this skill had it upside down, and so did `VandV-Plan.md` until 2026-12-22, so plans written from it before then need a check. Used that way, the most dangerous part gets the least checking. IEC 61508 (SIL 4) and ISO 26262 (ASIL D) also count upwards. DO-178C goes the other way: level A is the most severe.

## Editions

Looked up in December 2026 unless marked. Look again before citing.

| Old, still often cited | Current | Note |
|---|---|---|
| IEEE 830 | ISO/IEC/IEEE 29148:2018 | Outline of the SRS is in clause 8.5, contents in 9.6 |
| IEEE 829, 29119-3:2013 | ISO/IEC/IEEE 29119-3:2021 | |
| 12207:2008, 12207:2017 | ISO/IEC/IEEE 12207:2026 | |
| 15288:2015 | ISO/IEC/IEEE 15288:2023 | Not looked up again |
| 14764:2006 | ISO/IEC/IEEE 14764:2022 | |
| IEEE 1012-2012, -2016 | IEEE 1012-2024 | "1012-2017" was the 2016 edition with a correction |
| 25010:2011, eight characteristics | ISO/IEC 25010:2023, **nine** | See the sections file |
| 27001:2013, 114 controls | ISO/IEC 27001:2022, 93 controls | Four themes |
| 31000:2009 | ISO 31000:2018 | |
| 21500:2012 | ISO 21502:2020 | |
| 40500:2012 (WCAG 2.0) | ISO/IEC 40500:2025 (WCAG 2.2) | |
| ISO 9001:2015 | ISO 9001:2026 | Published September 2026; old certificates run on for three years |
| ISO/IEC 15504 | ISO/IEC 33000 series | Not looked up again |

## Wrong names

- `ISO/IEC 20000-1`, without IEEE. The same goes for 27001 and 25010.
- `ISO 31000` and `ISO 22301`, without IEC.
- `ISO/IEC/IEEE` for 12207, 15288, 14764, 29148, 29119 and 42010.
- `IEEE` alone for 828, 730 and 1012.
