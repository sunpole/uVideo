# GUI Plan

v0.6.0 does not implement a GUI, EXE, Android app, or autopublishing. This file
only records likely future directions.

## Local Web UI

A local web interface could expose config editing, text file selection, template
selection, preview render, batch run, and history browsing.

## Desktop GUI

A desktop GUI could wrap the same config and queue APIs without changing
renderer behavior. It should keep `python app.py` working.

## EXE Packaging

Packaging can be considered after the CLI workflow is stable. It should include
clear FFmpeg and asset-path handling.

## Android Lab

Android remains a later experiment. It should not affect the Python desktop
renderer or current repository licensing.
