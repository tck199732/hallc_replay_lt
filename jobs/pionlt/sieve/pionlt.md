# PionLT optics datasets

This inventory covers confirmed Hall C carbon sieve runs from PionLT
(2021–2022), including the CaFe optics taken during the August 2022 run.
A physical run can provide data for HMS, SHMS, or both. Sieve insertion
and data availability are assessed independently for each arm.

HeeP, luminosity, BCM, beam-position tests, and junk runs are excluded.
Short sieve checkouts are identified in the tables; inclusion does not
establish suitability for a calibration fit.

## Data discovery

On JLab ifarm, full replay files for the September 19 and November 7–8,
2021 sieve runs were found in the shared optics replay directory:

```text
/lustre24/expphy/volatile/hallc/c-kaonlt/ckin/KaonLT_analysis/Replay/ROOTfiles/Analysis/50k
```

| Spectrometer | Filename pattern | Example |
| --- | --- | --- |
| HMS | `hms_coin_replay_production_<run>_-1.root` | `hms_coin_replay_production_12226_-1.root` |
| SHMS | `shms_coin_replay_production_<run>_-1.root` | `shms_coin_replay_production_13045_-1.root` |

The 2022 online replay directory is:

```text
/cache/hallc/c-pionlt/analysis/pionLT-Online_Analysis_Files-2022/ROOTfiles/Analysis/50k
```

The 2022 directory has `<arm>_coin_replay_production_<run>_latest.root`
links, including HMS 14973 and SHMS 14913, but the checked links no longer
resolved to readable files. Check availability before use. For missing
replays, look for the raw runs under `/cache/hallc/c-pionlt/raw` and verify
the period-specific replay configuration. An arm's filename alone does
not confirm that it contains usable sieve tracks.

## Field definitions

| Field | Description |
| --- | --- |
| Beam energy (GeV) | Setting label from the shift or analysis records; not a per-run energy measurement. |
| Runs | Physical run numbers linked to their Elog start entries. Each run in a multi-run row was checked individually. |
| Date | Run start date in HCLOG. |
| Momentum (GeV/c) | Signed central spectrometer momentum, including polarity. |
| Angle (deg) | Magnitude of the central spectrometer angle, normally from start-run EPICS. Replay angle signs follow the arm convention. |
| Sieve | Insertion and position, based on collimator readback, shift records, or sieve replay. |
| Carbon configuration | Target identity; see the installed configurations below. |
| Foil z (cm) | Nominal longitudinal position relative to the target center. |
| Raster | Fast-raster status at run start, from measured currents and shift notes. |
| Sweeper | Sweeper magnet status, requiring evidence independent of raster. |
| Comment | Documented trigger, tuning, or data-quality details. |

`—` denotes unverified metadata or an empty comment.

### Carbon configuration

The [August 2021–February 2022][target21] and [June–August 2022][target22]
Hall C target reports give the same carbon configurations:

| Carbon configuration | Number of foils | Nominal foil z (cm) | Thickness per foil (g/cm²) | Approx. thickness per foil (% X₀) |
| --- | ---: | --- | ---: | ---: |
| Carbon 0.5% | 1 | 0 | 0.1749 ± 0.00035 | 0.41 |
| Optics 1 | 2 | −8, +8 | 0.044 ± 0.001 | 0.10 |
| Optics 2 | 2 | −3, +3 | 0.044 ± 0.001 | 0.10 |

`Carbon 0.5%` is the operational target name. The last column uses the
reported areal densities and a carbon radiation length of approximately
42.7 g/cm². Exact installed foil offsets from nominal are unverified.

## HMS

| Beam energy (GeV) | Runs | Date | Momentum (GeV/c) | Angle (deg) | Sieve | Carbon configuration | Foil z (cm) | Raster | Sweeper | Comment |
| ---: | --- | --- | ---: | ---: | --- | --- | --- | --- | --- | --- |
| 5.985 | [13045][e13045], [13046][e13046] | 2021-11-07 | −2.000 | 31.170 | In | Carbon 0.5% | 0 | OFF | — | Prescale changed for 13046 |
| 5.985 | [13047][e13047], [13048][e13048] | 2021-11-07 | −2.000 | 31.170 | In | Optics 2 | −3, +3 | OFF | — | — |
| 5.985 | [13049][e13049], [13050][e13050] | 2021-11-08 | −2.000 | 31.170 | In | Optics 1 | −8, +8 | ON | — | — |
| 8.479 | [16186][e16186] | 2022-08-14 | −5.878 | 12.980 | In | Carbon 0.5% | 0 | ON | — | — |
| 8.479 | [16187][e16187] | 2022-08-14 | −5.878 | 12.980 | In | Optics 1 | −8, +8 | ON | — | — |
| 9.200 | [11824][e11824], [11825][e11825] | 2021-09-08 | −3.738 | 15.000 | In | Optics 1 | −8, +8 | OFF | — | See raster note |
| 9.200 | [11826][e11826] | 2021-09-08 | −3.738 | 15.000 | In | Optics 2 | −3, +3 | OFF | — | — |
| 9.200 | [11827][e11827], [11828][e11828] | 2021-09-08 | −3.738 | 15.000 | In | Carbon 0.5% | 0 | OFF | — | 11828 used the HMS 3/4 trigger |
| 9.200 | [11845][e11845] | 2021-09-09 | −3.738 | 15.000 | In | Carbon 0.5% | 0 | OFF | — | HMS Q3 follow-up; sieve pattern confirmed |
| 9.200 | [12224][e12224] | 2021-09-19 | −1.026 | 16.700 | In | Carbon 0.5% | 0 | OFF | — | Reference Q3 tune |
| 9.200 | [12225][e12225] | 2021-09-19 | −1.026 | 16.700 | In | Carbon 0.5% | 0 | OFF | — | Q3 +1%; replay shows a tilt |
| 9.200 | [12226][e12226], [12227][e12227] | 2021-09-19 | −1.026 | 16.700 | In | Carbon 0.5% | 0 | OFF | — | HMS 3/4 trigger |
| 9.200 | [12229][e12229] | 2021-09-19 | −1.026 | 16.700 | In | Carbon 0.5% | 0 | OFF | — | Q3 +0.5%; restored EL_REAL trigger |
| 9.200 | [12230][e12230] | 2021-09-19 | −1.026 | 16.700 | In | Carbon 0.5% | 0 | OFF | — | EL_REAL trigger |
| 10.536 | [14964][e14964] | 2022-06-16 | −4.400 | 12.500 | In | Carbon 0.5% | 0 | OFF | — | HMS optics checkout |
| 10.536 | [14970][e14970], [14971][e14971], [14972][e14972] | 2022-06-17 | −6.792 | 12.500 | In | Optics 1 | −8, +8 | ON | — | 14972 followed removal of the SHMS sieve |
| 10.536 | [14973][e14973] | 2022-06-17 | −6.792 | 12.500 | In | Carbon 0.5% | 0 | ON | — | Replay shows a target-y offset |
| 10.536 | [16023][e16023], [16030][e16030], [16031][e16031], [16032][e16032], [16033][e16033] | 2022-08-08 | −5.587 | 12.480 | In | Carbon 0.5% | 0 | ON | — | CaFe; 16030 and 16032 were short prescale checks |
| 10.536 | [16024][e16024], [16025][e16025], [16029][e16029], [16034][e16034], [16035][e16035] | 2022-08-08 | −5.587 | 12.480 | In | Optics 1 | −8, +8 | ON | — | CaFe; verify statistics for each arm |

### Optics calibration groups

Group assignments are deferred; see [Grouping methodology](#grouping-methodology).

## SHMS

| Beam energy (GeV) | Runs | Date | Momentum (GeV/c) | Angle (deg) | Sieve | Carbon configuration | Foil z (cm) | Raster | Sweeper | Comment |
| ---: | --- | --- | ---: | ---: | --- | --- | --- | --- | --- | --- |
| 5.985 | [13045][e13045], [13046][e13046] | 2021-11-07 | −2.000 | 20.000 | In, centered | Carbon 0.5% | 0 | OFF | — | Prescale changed for 13046 |
| 5.985 | [13047][e13047], [13048][e13048] | 2021-11-07 | −2.000 | 20.000 | In, centered | Optics 2 | −3, +3 | OFF | — | — |
| 5.985 | [13049][e13049], [13050][e13050] | 2021-11-08 | −2.000 | 20.000 | In, centered | Optics 1 | −8, +8 | ON | — | — |
| 10.536 | [14909][e14909], [14910][e14910], [14911][e14911] | 2022-06-12 | −5.530 | 12.000 | In, centered | Carbon 0.5% | 0 | OFF | — | Checkout; conflicting raster comments |
| 10.536 | [14912][e14912], [14913][e14913] | 2022-06-12 | −8.035 | 10.000 | In, centered | Carbon 0.5% | 0 | OFF | — | 14912 was short; SHMS sieve pattern confirmed for 14913 |
| 10.536 | [14968][e14968], [14969][e14969] | 2022-06-17 | −8.035 | 9.990 | In, centered | Optics 1 | −8, +8 | OFF | — | HMS dipole interlocked; 14968 was short |
| 10.536 | [16023][e16023] | 2022-08-08 | −8.550 | 6.800 | In, centered | Carbon 0.5% | 0 | ON | — | CaFe; choppy beam |
| 10.536 | [16024][e16024], [16025][e16025] | 2022-08-08 | −8.550 | 6.800 | In, centered | Optics 1 | −8, +8 | ON | — | CaFe; prescale changed for 16025 |
| 10.536 | [16029][e16029] | 2022-08-08 | −8.550 | 7.500 | In, centered | Optics 1 | −8, +8 | ON | — | CaFe |
| 10.536 | [16030][e16030], [16031][e16031] | 2022-08-08 | −8.550 | 7.500 | In, centered | Carbon 0.5% | 0 | ON | — | CaFe; 16030 set the prescale |
| 10.536 | [16032][e16032], [16033][e16033] | 2022-08-08 | −8.550 | 8.300 | In, centered | Carbon 0.5% | 0 | ON | — | CaFe; 16032 set the prescale |
| 10.536 | [16034][e16034], [16035][e16035] | 2022-08-08 | −8.550 | 8.300 | In, centered | Optics 1 | −8, +8 | ON | — | CaFe |

### Unresolved PionLT runs

- **14970–14971 SHMS:** The start-run readbacks confirm the centered SHMS
  sieve was still in. The runs were taken for HMS, however, and the
  [14970][end14970] and [14971][end14971] end entries do not show SHMS
  triggers. The archived replay links do not establish usable SHMS tracks.
  Keep these runs out of the SHMS inventory pending a replay check.
- **14914–14915 and 14926–14927:** The first pair have stale carbon-sieve
  comments but were taken with the target out; the second pair were FADC/
  EDTM tests with Optics 1 selected. The [June 12 shift summary][june12]
  documents the change to energy measurement and the DAQ tests.
- **13051:** The start comment repeats the carbon-sieve setup, but the
  target was LH₂ and both sieves had been [removed][novout]. The
  [owl shift summary][novowl] marks the run junk.
- **12228:** No start or end entry was found between 12227 and 12229.
  A [replay parameter interval][lowparam] spanning 12224–12230 is not
  evidence that 12228 was recorded.
- **All settings:** Sweeper state remains unverified. Track statistics,
  replay availability, and suitability of short or mis-tuned runs still
  need to be checked before fitting. The CaFe entries establish the carbon
  and sieve configuration for both arms, not the usable yield in each arm.

## Metadata notes

- Start-run `first_epics_30.results` attachments supply signed
  `HMS_Momentum` and `SHMS_Momentum`, the central angle readbacks, and
  `HCCO:HMS:POSRB`/`HCCO:SHMS:POSRB` for the collimators. Around
  −3.177 × 10⁸ counts is HMS sieve and −1.147 × 10⁸ is SHMS centered
  sieve. Use the run notes when readbacks are disconnected, as for HMS
  [12224][e12224] ([insertion][lowin], [sieve replay][lowreplay]) and
  [14972][e14972] ([swing summary][june17]).
- Fast-raster measured currents near 0.07–0.14 A support OFF; active
  settings show roughly 12–22 A in the listed runs. Stored raster widths
  and templated start comments are not evidence of active rastering.
  In particular, the [unrastered beam request][june12beam] confirms
  Carbon 0.5% and supports the OFF readbacks for 14909–14913 despite
  the starts' `??` target and `Raster ON` comments.
- **5.985 GeV:** The [checklist][novcheck] records this energy and gives
  HMS 31.15° and SHMS 19.98° by TV, versus GUI/start EPICS 31.17° and
  20.00°. `HALLC:p` read about 5.965 GeV; the [energy comparison][novenergy]
  notes a roughly 20 MeV offset between the Hall arc and BEM. The
  [rastered Optics 1 shift][novraster] identifies the actual ±8 cm target
  for 13049–13050 despite the [target-change title][novtarget] saying ±10 cm.
  The repeated `carbon 0.5%` comment is stale for 13047–13050.
- **9.200 GeV:** This is the [running-period label][septsetting]. The
  [September 20 arc result][septarc] was 9.172705 ± 0.003748 GeV;
  start-run `HALLC:p` readings were about 9.157–9.158 GeV. The
  [September 8 note][septtest] describes a raster-on delivery test between
  the 11824 and 11825 starts, which both read OFF. For 11845 the start
  comment says `heep running`, but the [HMS sieve replay][q3replay]
  confirms that this carbon run tested the Q3 tune. The
  [low-momentum setup][lowsetup] confirms raster OFF on September 19, and
  [the Q3 comparison][lowreplay] distinguishes 12224 from 12225.
- **10.536 GeV:** The label follows the [2022 kinematics records][highsetting].
  June 12 and June 17 start `HALLC:p` values were about 10.537–10.540 GeV;
  the CaFe sequence reads about 10.542 GeV. The [SHMS replay][june12replay]
  corroborates 14913. The [June 17 dipole report][june17dipole] explains
  why 14968–14969 were SHMS-only even though both sieves were inserted.
  The [CaFe shift summary][cafe] identifies 16023 as single-foil optics
  even though its start entry says `Production`; it also distinguishes
  the carbon runs from the interleaved LH₂/HeeP runs.
- **8.479 GeV:** From the [August 12 replay kinematics update][augenergy].
  For 16186–16187 the HMS angle was [13.000° by TV][augangle] and 12.980°
  by EPICS. The [rate study][augreplay] title and start EPICS give the HMS
  momentum magnitude as 5.878 GeV/c; the 5.587 GeV/c in that study's body
  conflicts with both. SHMS had the ordinary collimator in.

## References

- Elog coverage: HCLOG and PION_LT title searches from August 2021 through
  the [September 9, 2022 end of running][pionend], using optics, sieve, and
  carbon-target variants, plus nearby starts, ends, shift summaries, and
  selected attachments. Untagged runs or entries without identifying
  titles can still limit completeness.
- [Pion LT 2021 and 2022 status-page update][status]
- [Hall C target report, August 2021–February 2022][target21]
- [Hall C target report, June–August 2022][target22]
- [Optics 1 GUI label correction][targetgui]
- [November 2021 sieve configuration][novsieve]
- [June 2022 SHMS and HMS sieve insertion][junein]

## Grouping methodology

Use the [KaonLT grouping methodology](kaonlt.md#grouping-methodology) as a
starting point after data-quality checks. Group HMS and SHMS independently
by beam setting, signed momentum, central angle, target and foil geometry,
sieve position, and raster. Check optics magnet tuning, trigger configuration,
sweeper state, and arm-specific track statistics before merging datasets.

### Run exclusions

Check the short prescale and checkout runs, the September HMS Q3 scan,
and the CaFe arm-specific trigger statistics before assigning groups.

[e11824]: https://logbooks.jlab.org/entry/3902350
[e11825]: https://logbooks.jlab.org/entry/3902368
[e11826]: https://logbooks.jlab.org/entry/3902393
[e11827]: https://logbooks.jlab.org/entry/3902422
[e11828]: https://logbooks.jlab.org/entry/3902437
[e11845]: https://logbooks.jlab.org/entry/3902984
[e12224]: https://logbooks.jlab.org/entry/3908449
[e12225]: https://logbooks.jlab.org/entry/3908455
[e12226]: https://logbooks.jlab.org/entry/3908461
[e12227]: https://logbooks.jlab.org/entry/3908463
[e12229]: https://logbooks.jlab.org/entry/3908466
[e12230]: https://logbooks.jlab.org/entry/3908484
[e13045]: https://logbooks.jlab.org/entry/3938520
[e13046]: https://logbooks.jlab.org/entry/3938526
[e13047]: https://logbooks.jlab.org/entry/3938548
[e13048]: https://logbooks.jlab.org/entry/3938589
[e13049]: https://logbooks.jlab.org/entry/3938618
[e13050]: https://logbooks.jlab.org/entry/3938646
[e14909]: https://logbooks.jlab.org/entry/4001675
[e14910]: https://logbooks.jlab.org/entry/4001677
[e14911]: https://logbooks.jlab.org/entry/4001680
[e14912]: https://logbooks.jlab.org/entry/4001688
[e14913]: https://logbooks.jlab.org/entry/4001690
[e14964]: https://logbooks.jlab.org/entry/4003570
[e14968]: https://logbooks.jlab.org/entry/4003668
[e14969]: https://logbooks.jlab.org/entry/4003671
[e14970]: https://logbooks.jlab.org/entry/4003818
[e14971]: https://logbooks.jlab.org/entry/4003826
[e14972]: https://logbooks.jlab.org/entry/4003921
[e14973]: https://logbooks.jlab.org/entry/4003951
[e16023]: https://logbooks.jlab.org/entry/4025932
[e16024]: https://logbooks.jlab.org/entry/4025958
[e16025]: https://logbooks.jlab.org/entry/4025963
[e16029]: https://logbooks.jlab.org/entry/4026016
[e16030]: https://logbooks.jlab.org/entry/4026035
[e16031]: https://logbooks.jlab.org/entry/4026043
[e16032]: https://logbooks.jlab.org/entry/4026057
[e16033]: https://logbooks.jlab.org/entry/4026059
[e16034]: https://logbooks.jlab.org/entry/4026068
[e16035]: https://logbooks.jlab.org/entry/4026070
[e16186]: https://logbooks.jlab.org/entry/4028949
[e16187]: https://logbooks.jlab.org/entry/4028974
[augangle]: https://logbooks.jlab.org/entry/4028943
[augenergy]: https://logbooks.jlab.org/entry/4027957
[augreplay]: https://logbooks.jlab.org/entry/4028989
[cafe]: https://logbooks.jlab.org/entry/4025938
[end14970]: https://logbooks.jlab.org/entry/4003824
[end14971]: https://logbooks.jlab.org/entry/4003833
[highsetting]: https://logbooks.jlab.org/entry/4004985
[june12]: https://logbooks.jlab.org/entry/4001740
[june12beam]: https://logbooks.jlab.org/entry/4001674
[june12replay]: https://logbooks.jlab.org/entry/4001709
[june17]: https://logbooks.jlab.org/entry/4003898
[june17dipole]: https://logbooks.jlab.org/entry/4003656
[junein]: https://logbooks.jlab.org/entry/4003647
[lowin]: https://logbooks.jlab.org/entry/3908438
[lowparam]: https://logbooks.jlab.org/entry/3908523
[lowreplay]: https://logbooks.jlab.org/entry/3908519
[lowsetup]: https://logbooks.jlab.org/entry/3908441
[novcheck]: https://logbooks.jlab.org/entry/3938542
[novenergy]: https://logbooks.jlab.org/entry/3938984
[novout]: https://logbooks.jlab.org/entry/3938659
[novowl]: https://logbooks.jlab.org/entry/3938619
[novraster]: https://logbooks.jlab.org/entry/3938605
[novsieve]: https://logbooks.jlab.org/entry/3938515
[novtarget]: https://logbooks.jlab.org/entry/3938611
[pionend]: https://logbooks.jlab.org/entry/4039524
[q3replay]: https://logbooks.jlab.org/entry/3903149
[septarc]: https://logbooks.jlab.org/entry/3909335
[septsetting]: https://logbooks.jlab.org/entry/3905337
[septtest]: https://logbooks.jlab.org/entry/3902359
[status]: https://logbooks.jlab.org/entry/4016882
[target21]: https://logbooks.jlab.org/entry/3987258
[target22]: https://logbooks.jlab.org/entry/3999623
[targetgui]: https://logbooks.jlab.org/entry/3901897
