# Templates

Templates are JSON files in `templates/`. Enable them in `uvideo/config.py`:

```python
USE_TEMPLATE = True
TEMPLATE_NAME = "simple_dark"
```

uVideo loads `templates/simple_dark.json` and applies known settings over
`config.py` before validation and rendering.

Example:

```json
{
  "TEXT_MODE": "scroll",
  "TEXT_FONT_SIZE": 62,
  "TEXT_COLOR": [255, 255, 255],
  "BACKGROUND_LAYER_MODE": "color",
  "BACKGROUND_COLOR": [10, 10, 10],
  "MIDDLE_LAYER_ENABLED": true,
  "MIDDLE_LAYER_OPACITY": 0.35,
  "DEBUG_MODE": false
}
```

Color arrays are converted to tuples. Unknown keys and unsafe path/file keys are
logged as warnings and ignored.

Included templates:

- `simple_dark`
- `bible_scroll`
- `quote_static`
