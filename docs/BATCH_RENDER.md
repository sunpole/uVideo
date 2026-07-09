# Batch Render

Batch render processes every `.txt` file in `input/texts/`.

Enable it in `uvideo/config.py`:

```python
BATCH_MODE = True
```

Files are sorted by filename. Empty files are skipped when
`BATCH_SKIP_EMPTY_TEXTS = True`. Failed jobs do not stop the queue when
`BATCH_CONTINUE_ON_ERROR = True`.

Default output names:

- `output/video_{index:03d}_{slug}.mp4`
- `output/preview_{index:03d}_{slug}.png`

The `{index}` value is the sorted file index starting at 1. The `{slug}` value
comes from the input filename.

Run:

```powershell
.\.venv\Scripts\python.exe app.py
```

The console and `logs/render.log` include total files, successes, skips, errors,
and total render time.
