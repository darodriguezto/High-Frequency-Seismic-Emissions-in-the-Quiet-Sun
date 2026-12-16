# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

Code for an MSc thesis in Astronomy on high-frequency seismic emission in the quiet Sun. It compares helioseismic-holography egression power maps with magnetic pores, photospheric flows, and oscillations in AIA 171/304 and MiHI (Hα), mainly for **2018-08-25 around 09:12 UT**. `data/2024_07_03/` is a secondary DKIST/VBI dataset.

The work lives in Jupyter notebooks. `codes/` holds the functions extracted from them.

## Environments and running

There is no build, linter, test suite or dependency file. **`test/` contains exploratory and analysis notebooks, not automated tests**, including the most recent work; `notebooks/` holds the cleaner pipelines.

- Conda env `sunpy`: almost every notebook. `conda activate sunpy`
- Conda env `dkist`: DKIST/ASDF notebooks and the Google Drive helpers (`googleapiclient` is only installed here).
- `pyflowmaps` (LCT) is installed from `git+https://github.com/Hypnus1803/pyflowmaps`.
- Motion magnification imports `magnify.py` from `~/motion_magnification`, outside this repo.
- Neither env has `nbconvert`, so notebooks cannot be executed headlessly as things stand.

Quick check that the shared modules import, from the repo root:

```bash
conda run -n sunpy python -c "import codes.egression_bubble_detection, codes.pore_detection, codes.pore_tracking, codes.external.wave_tracking"
```

Notebooks use paths relative to their own folder (`../data/...`, `../results/...`), so the kernel must start there. Imports of `codes/` are inconsistent: some notebooks add the repo root to `sys.path` (`from codes.x import ...`), others add `../codes` (`from x import ...`).

## How the pieces connect

Notebooks communicate through files on disk, so changing a producer's output affects its consumers:

| Producer | File | Used by |
|---|---|---|
| `notebooks/Egression_Bubble_Pipeline` | `data/2018_08_25/supergranule_masks_geometry.npz` | pore/acoustic, MiHI ROI and supergranule notebooks |
| `notebooks/Pore_Masks` | `data/2018_08_25/pores/{persistent_pore_tracks_4,ranked_regions_MAG_24,selected_pores_MAG_24_frame0}.npz` | pore acoustic/magnetic and supergranule notebooks |
| `test/FOV_coalignment` | `test/mihi_roi.npz` (helioprojective arcsec), `test/mihi_roi_postel_px.npz` (Postel pixels) | everything that locates the MiHI field of view |
| `test/AIA_WoW_MM_*` | `cubes_aia{band}_{W}min_k{K}_w{WIDTH}.npz`, `td_all.npz`, `tracking_input_*.npz` in `results/2018_08_25/AIA_wow_mm*/` | `AIA_Wave_Tracking_Analysis`, `MiHI_AIA_comparison` |
| `test/extrapolacion_footpoint` | `results/2018_08_25/extrapolacion/<time>/lineas.npz` | `wow_aia304_lineas` |

- **Egression bubbles** (`codes/egression_bubble_detection.py`): load maps → `gaussian_smooth_valid` → `detect_egression_bubbles` (percentile threshold, morphology, distance transform, watershed).
- **Pores** (`codes/pore_detection.py`, `codes/pore_tracking.py`): `detect_magnetic_regions` → `filter_regions_by_radius` → a list of `{frame, magnetogram, selected_regions}` dicts in increasing frame order → `track_pores` → `select_persistent_pores`. Tracks cannot bridge a missed detection. `pore_id` is the rank by |mean B|, not the `track_id`.
- **Wave tracking** (`codes/external/wave_tracking/`): Python port of the IDL Auto-NUWT routines (`locate_things` → `follow_threads` → `patch_up_threads` → `apply_fft`).

## Data conventions and pitfalls

- **Common grid:** the HMI cubes in `data/2018_08_25/cubes/` (`CONTIN_09.125`, `DOPP_24`, `MAG_24`) and the egression maps share a 1024×1024 tracked Postel projection, 0.0005 R☉/px (≈348 km), with a 45 s cadence for the cubes. Arrays are `(t, y, x)`.
- **`*_cropped.fits` egression maps are still 1024×1024**, so pixel coordinates do not change. Everything outside the central ~150–844 px square is set to 0, and those zeros must be treated as invalid (`exclude_zeros=True` turns them into NaN). `data/2018_08_25/crop_test.sh` creates them with external tools.
- **Time coverage differs:** the continuum cube covers ~14.9 h, while the egression maps integrate 24 h.
- **Memory:** `MAG_24.fits` is 16 GB. Read single frames with `pore_detection.load_magnetogram_frame` (memmap) rather than loading the cube.
- **Time–distance orientation:** `td_all.npz` stores `(time, distance)` under keys `{band}_{window}min_{slit}_{kind}`, with slit positions in `..._s`. The wave-tracking code expects `(distance, time)`, so transpose first. Its defaults (`res=0.03`, `cad=1.35`) are not AIA values; pass the AIA slit step (~0.602″) and 12 s.
- **AIA slit names:** S slits cross the fibril (transverse oscillations appear as wiggles); C slits run along it (propagation appears as inclined streaks).
- **MiHI:** slits are defined on the horizontally flipped image (`np.fliplr`). The cadence is unresolved: the cube's time axis gives ~0.8 s, while the observation interval implies ~1.24 s. Measured periods scale with this choice, so state which one is used.
- **Misleading filename:** `test/AIA_WoW_MM_windows_8_12_20min.ipynb` is currently configured for 10/15/25 min windows and writes to `AIA_wow_mm_10_15_25min/`.
- `notebooks/Photospheric_flow_map_clean.ipynb` looks for `mihi_roi_postel_px.npz` in its own folder, but the file is in `test/`.

## Repository policy

- FITS files are never versioned; notebooks, `.npz` and `.npy` are. Folders that would otherwise be empty keep a `.gitkeep`.
- Never commit files over 50 MB (three older ones are already tracked). Large regenerable arrays are ignored by name in `.gitignore`.
- Write commit messages in Spanish, one commit per topic. Show the commit list and wait for confirmation before pushing. Push only `main`, never with `--force` or `--all`.
- Work is synchronised between two computers through GitHub. `docs/INSTRUCCIONES_OTRO_COMPUTADOR.md` covers the procedure and lists the data that must be copied separately.

## Contexto científico
- Observación 2018-08-25, tiempo central 09:12 UT, footpoint positivo en (25", 41") HPC, Sol en calma cerca del centro del disco.
- MiHI (SST): cubo data/2018_08_25/cubes/all_atm_2comp.fits, parámetro 32 = núcleo Hα, 0.066"/px, imagen en marco fliplr.
  ROI en mihi_roi.npz (centro 25",41", 8.3"x7.6", 23.05°). 5 slits Hα (H1–H5) perpendiculares a la fibrilla.
- AIA: recortes nivel 1 con tracking (~100"), en data/2018_08_25/AIA/171 y /304, 12 s de cadencia, 07:41–10:41 UT.
- HMI: magnetogramas hmi.M_720s de disco completo (09:00, 09:12, 09:24 TAI).
- Extrapolación de campo potencial local (FFT, caja CEA ~175 Mm) → results/2018_08_25/extrapolacion/<tiempo>/lineas.npz
- WoW bilateral (watroo) solo para visualizar; las medidas se hacen sobre datos originales.

## Convenciones
- Entorno conda: sunpy (activar con `conda activate sunpy` antes de ejecutar notebooks o scripts).
- Comentarios y textos de los notebooks en español.
- No modificar datos originales en data/; resultados en results/.
- Git: nunca versionar FITS, credenciales ni archivos de más de 50 MB. Push solo de main; nunca --force ni --all.
- El cubo MiHI no es descargable: no borrarlo ni moverlo.
