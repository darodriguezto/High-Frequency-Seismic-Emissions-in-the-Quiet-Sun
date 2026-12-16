# Sincronizar el repositorio en otro computador

Desde diciembre de 2026 los archivos FITS ya no se guardan en git.

> **Importante:** si el otro computador ya tiene una copia del repositorio, el
> primer `git pull` **borrará de esa carpeta los FITS que antes estaban
> versionados** (unos 53 archivos, según la versión que tenga). Haz el respaldo del paso 2 antes del `pull`.

Si el otro computador **no** tiene el repositorio, ve directo a
[Instalación nueva](#instalación-nueva).

Todos los comandos se ejecutan desde la carpeta principal del repositorio.

## Si ya tienes el repositorio

### 1. Revisar si hay trabajo sin guardar

```bash
git branch --show-current
git status
git fetch origin
git log --oneline origin/main..main
```

- La rama debe ser `main`.
- Si `git status` muestra cambios tuyos, haz commit o guárdalos con
  `git stash -u` antes de seguir.
- Si el último comando muestra commits, ese computador tiene trabajo que no
  está en GitHub. No hagas `pull` hasta decidir cómo integrarlo.

### 2. Respaldar los FITS versionados

```bash
mkdir -p ../respaldo_fits
git ls-files -z '*.fits' | rsync -a --from0 --files-from=- ./ ../respaldo_fits/
```

Comprueba que los dos números coinciden:

```bash
git ls-files '*.fits' | wc -l
find ../respaldo_fits -name '*.fits' | wc -l
```

### 3. Actualizar

```bash
git pull --ff-only origin main
```

Si git se detiene con un error, no uses `--force` ni `git reset --hard`: lee el
mensaje y resuelve primero los archivos que menciona.

### 4. Devolver los FITS a su lugar

```bash
rsync -a --ignore-existing ../respaldo_fits/ ./
git status
```

`git status` no debe mostrar los FITS, porque el `.gitignore` ya los excluye.
Cuando compruebes que todo está bien, puedes borrar `../respaldo_fits`.

Si usaste `git stash -u` en el paso 1, recupera tus cambios con `git stash pop`.

## Instalación nueva

```bash
git clone git@github.com:darodriguezto/High-Frequency-Seismic-Emissions-in-the-Quiet-Sun.git
```

Descarga los notebooks, scripts, resultados y la estructura de carpetas, pero no
los archivos de la siguiente sección.

## Archivos que hay que copiar aparte

No están en GitHub. Copia solo los que necesites, con un disco externo o `rsync`,
y respeta la misma ruta:

| Archivos | Ubicación |
|---|---|
| FITS (unos 310 GB en total) | `data/`, sobre todo `AIA/`, `HMI/` y `cubes/` de `data/2018_08_25/` |
| `TEMPLATE.fits` y `Rect_Mask.fits` | Carpeta principal |
| `cubes_aia171_25min_k5_w12.npz` (71 MB) | `results/2018_08_25/AIA_wow_mm_10_15_25min/` |
| `cubes_aia304_25min_k5_w12.npz` (72 MB) | `results/2018_08_25/AIA_wow_mm_10_15_25min/` |
| `lct_fullfield_f0000-1189_fwhm9000km.npz` (57 MB) | `test/output_lct_fullfield/` |
| Listas `.txt` (`STACK_MAP`, `STACK_LIST`, `TIMES_LIST`) | `data/2018_08_25/cubes/` y subcarpetas |
| Video de MiHI, `.mp4` (130 MB) | `data/2018_08_25/cubes/` |
| Videos de prueba | `test/videos/` |

Para usar las herramientas de Google Drive hace falta también un
`credentials.json` vigente en `codes/drive_utils/`. Nunca lo subas a git.

## Rutina diaria

```bash
git pull --ff-only origin main     # al empezar
git status                         # antes de guardar
git add <archivos>
git commit -m "Mensaje claro"
git push origin main               # al terminar
```

- Haz `push` al terminar en un computador y `pull` al empezar en el otro.
- No subas archivos de más de 50 MB; GitHub rechaza los de más de 100 MB.
- No uses `--force` ni `--all`.
