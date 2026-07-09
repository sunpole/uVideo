# Render History

History is enabled by default:

```python
HISTORY_ENABLED = True
```

uVideo appends one JSON object per job to:

```text
history/render_history.jsonl
```

Each row includes:

- timestamp
- project version
- single or batch mode
- input text file
- output video and preview paths
- text mode and render mode
- template name
- duration, FPS, codec, bitrate
- success flag
- error text
- render time in seconds

`history/` is runtime output and is ignored by git.
