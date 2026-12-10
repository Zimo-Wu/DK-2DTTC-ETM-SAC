<h1 align="center">From Risk Perception to Evasive Action</h1>

<p align="center">
  <strong>A Pose-Aware Collision-Time Measure and a Dual-Branch Temporal Policy for Vehicle–Cyclist Interactions</strong>
</p>

<p align="center">
  DK-2DTTC and ETM-SAC for collision risk assessment and evasive behavior modeling in human-driven vehicle (HDV)–cyclist encounters, with code examples and representative trajectories.
</p>

<p align="center">
  <a href="#dk-2dttc">DK-2DTTC</a> ·
  <a href="#etm-sac">ETM-SAC</a> ·
  <a href="#trajectory-reconstruction">Reconstruction</a> ·
  <a href="#scenario-augmentation">Augmentation</a> ·
  <a href="#example-data">Data downloads</a> ·
  <a href="#quick-start">Quick start</a>
</p>

## DK-2DTTC

**Dynamic-Kinematic 2D Time-to-Collision** estimates the time to first body contact. It propagates both road users under their current acceleration, updates their headings and checks for contact between oriented bounding boxes. Circumscribed circles screen intervals before the finer contact search.

<p align="center">
  <a href="assets/methods/dk2dttc-search.png"><img src="assets/methods/dk2dttc-search.png" width="900" alt="Observed state, circle screening and fine search for first vehicle–cyclist contact"></a>
  <br>
  <sub><strong>Figure 3.</strong> Coarse-to-fine search from the observed state to predicted contact.</sub>
</p>

[View calculation flow (Figure 2)](assets/methods/dk2dttc-flow.png) · [Open Python example](examples/dk2dttc_example.py)

## ETM-SAC

**Efficient Time Mamba-SAC** uses a dual-branch encoder to capture sustained trends and brief adjustments in the interaction history and generate continuous HDV acceleration.

<p align="center">
  <a href="assets/methods/etm-sac-training.png"><img src="assets/methods/etm-sac-training.png" width="900" alt="ETM-SAC training workflow, from observed interaction history to policy update"></a>
  <br>
  <sub><strong>Figure 4.</strong> ETM-SAC training with post-action DK-2DTTC evaluation.</sub>
</p>

[Open dual-branch Python example](examples/etm_sac_example.py)

## Data

The observed trajectories come from the Argoverse 2 Motion Forecasting Dataset. Source scenario and participant IDs are provided for the three observed cases.

[Argoverse 2 download](https://argoverse.github.io/user-guide/tasks/motion_forecasting.html#download) · [Data guide](data/README.md) · [Source-case index](data/source_examples/index.csv)

## Trajectory reconstruction

The selected ETM-SAC policy reconstructs the HDV trajectory in closed loop while replaying the observed cyclist trajectory.

<p align="center">
  <a href="assets/paper-results/figure9a-reconstruction.png"><img src="assets/paper-results/figure9a-reconstruction.png" width="900" alt="Observed trajectories, DK-2DTTC and reconstructed HDV positions in the first case"></a>
  <br>
  <sub><strong>Figure 9(a).</strong> Observed trajectories, DK-2DTTC and reconstructed HDV positions.</sub>
</p>

[Figure 9(b)](assets/paper-results/figure9b-reconstruction.png) · [Figure 9(c)](assets/paper-results/figure9c-reconstruction.png) · [Prediction CSV for short windows from the Figure 6 cases](results/demo_reconstruction/demo_predictions.csv)

## Scenario augmentation

The selected policy generates additional HDV–cyclist encounters from paired seed trajectories. The paper examines how conflict rates and yielding patterns vary across combinations of initial speeds.

<table>
  <thead>
    <tr>
      <th align="center">Figure 12 · Conflict rates</th>
      <th align="center">Figure 13 · Yielding patterns</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td align="center"><a href="assets/paper-results/figure12-conflict-rates.png"><img src="assets/paper-results/figure12-conflict-rates.png" width="400" alt="Conflict rates across initial speed combinations"></a></td>
      <td align="center"><a href="assets/paper-results/figure13-yielding.png"><img src="assets/paper-results/figure13-yielding.png" width="350" alt="Yielding patterns across initial speed combinations"></a></td>
    </tr>
  </tbody>
</table>

## Example data

### Observed encounters

The three cases correspond to Figure 6(a)–(c). The processed CSVs contain the trajectories used in the figure and the estimated collision times in the `DK2DTTC` column.

| Encounter | Paper panel | Processed track CSV | Track CSV before smoothing | Road map |
|---|---|---|---|---|
| Same-direction closing | [Figure 6(a)](assets/paper-results/figure6a-observed.png) | [CSV](data/observed/MarkedFull_FeatureReady_4e3528ff-98c9-4ac0-8dd8-aa6abc52a4da.csv) | [CSV](data/source_examples/4e3528ff-98c9-4ac0-8dd8-aa6abc52a4da.csv) | [PNG](data/source_examples/4e3528ff-98c9-4ac0-8dd8-aa6abc52a4da.png) |
| Braking-induced closing | [Figure 6(b)](assets/paper-results/figure6b-observed.png) | [CSV](data/observed/MarkedFull_FeatureReady_ddf37df4-9c0f-4e09-93a5-b18d605bdb7d.csv) | [CSV](data/source_examples/ddf37df4-9c0f-4e09-93a5-b18d605bdb7d.csv) | [PNG](data/source_examples/ddf37df4-9c0f-4e09-93a5-b18d605bdb7d.png) |
| Lateral crossing | [Figure 6(c)](assets/paper-results/figure6c-observed.png) | [CSV](data/observed/MarkedFull_FeatureReady_a996dfb4-ecdb-4750-95b8-94f59883ed50.csv) | [CSV](data/source_examples/a996dfb4-ecdb-4750-95b8-94f59883ed50.csv) | [PNG](data/source_examples/a996dfb4-ecdb-4750-95b8-94f59883ed50.png) |

[Source scenario and track IDs](data/source_examples/index.csv) · [Observed case catalog](data/observed_examples.csv)

### Generated encounters

| Encounter | Trajectory file |
|---|---|
| HDV yielding | [Download CSV](data/augmented/hdv_yielding.csv) |
| Cyclist yielding | [Download CSV](data/augmented/cyclist_yielding.csv) |
| Low-speed encounter without a threshold conflict | [Download CSV](data/augmented/low_speed_no_conflict.csv) |

[Augmented case catalog and event labels](data/augmented_examples.csv)

## Quick start

Run the DK-2DTTC example from the repository root to calculate collision times for the three shared observed cases. This example uses the Python standard library.

```bash
python examples/dk2dttc_example.py
```

The ETM-SAC example illustrates dual-branch fusion and acceleration output with a synthetic history and randomly initialized example layers.

```bash
python -m pip install -r requirements.txt
python examples/etm_sac_example.py
```

## Citation

Please cite **From Risk Perception to Evasive Action: A Pose-Aware Collision-Time Measure and a Dual-Branch Temporal Policy for Vehicle–Cyclist Interactions** and [Wilson et al., _Argoverse 2: Next Generation Datasets for Self-driving Perception and Forecasting_](https://www.argoverse.org/av2.html).
