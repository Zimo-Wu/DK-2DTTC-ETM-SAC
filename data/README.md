# Data sources and fields

The source is the [Argoverse 2 Motion Forecasting Dataset](https://argoverse.github.io/user-guide/tasks/motion_forecasting.html#download). The [official download guide](https://argoverse.github.io/user-guide/getting_started.html#downloading-the-data) explains how to retrieve the original dataset. Use the `Scenario_ID` and track IDs in the [source-case index](source_examples/index.csv) to locate the three cases in the upstream data.

## Observed examples

The `observed/` folder contains three representative HDV–cyclist encounters from Argoverse 2, corresponding to Figure 6(a)–(c) in the paper. The `DK2DTTC` column reports the estimated time to first body contact in seconds. See the [example table](../README.md#example-data) and [case catalog](observed_examples.csv).

The `source_examples/` folder contains the HDV and cyclist tracks before smoothing and their road-context maps. The full source scenarios and HD maps are available through Argoverse 2.

## Augmented examples

The [catalog](augmented_examples.csv) lists three examples from the 60,000 generation attempts. The examples cover HDV yielding, cyclist yielding, and a low-speed encounter without a threshold conflict. The HDV acceleration comes from the trained policy. The cyclist is propagated under the seed's prescribed acceleration profile. The archived generation also applies small HDV position and heading offsets in addition to resampling HDV initial speed.

- `Initial_*_Speed_mps` describes the generation-start state. `*_Speed_At_Risk_Onset_mps` describes the first eligible regular frame with finite DK-2DTTC in [0, 10] s.
- `DK2DTTC_Conflict` marks at least one regular prediction frame with DK-2DTTC in [0, 2] s. `Geometric_Contact` records contact detected by the oriented-box check. The minimum regular prediction excludes the inserted contact sample.
- `Source_Seed_Label` identifies the seed's observed behavior. `Generated_Behavior` applies the yielding criteria to the generated sequence.

## Common CSV fields

| Field | Meaning |
|---|---|
| `Time` | Frame index on the observed or simulation timeline |
| `Time_s` | Elapsed seconds in generated files. Observed cases are sampled at 10 Hz |
| `Source_Time` | Source trajectory frame index associated with a generated state |
| `position_x_*`, `position_y_*` | Global positions in metres |
| `velocity_x_*`, `velocity_y_*` | Global velocity components in m/s |
| `ax_*`, `ay_*` | Global acceleration components in m/s² |
| `heading_*` | Heading in radians |
| `Command_Ax/Ay`, `Applied_Ax/Ay` | Requested HDV acceleration and acceleration applied after dynamics constraints |
| `DK2DTTC` | Estimated time to first body contact in seconds. `inf` denotes no predicted contact within the horizon |
| `Is_Regular_Frame`, `Is_Contact_Sample` | Regular simulation output and geometric contact sample indicators |

## Source and reuse

The underlying naturalistic trajectories are from the [Argoverse 2 Motion Forecasting Dataset](https://www.argoverse.org/av2.html), © 2021 Argo AI, LLC. Argoverse data are supplied under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/), subject to the [Argoverse terms](https://www.argoverse.org/about.html#terms-of-use). Changes in this project include pair selection, smoothing, time-window selection and annotations. The augmented trajectories retain provenance from the selected Argoverse 2 seeds. Obtain the original dataset through Argoverse for experiments using the broader training or seed collections.

