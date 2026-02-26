# Image Rotation + Metadata

## What this is

A small example set for showing rotating images in Home Assistant based on context
(for example `home`, `work`, `sleep`) and collecting image metadata through a
`command_line` sensor.

## Files

- `sensor-example.yaml` - `command_line` sensor example
- `dashboard-example.yaml` - dashboard card example: image only
- `dashboard-example-image-text.yaml` - dashboard card example: image + lorem text (layout based on image ratio)
- `gallery_sensor_example.py` - Python script that returns image lists and metadata

## Setup

1. Copy the Python script to `/config/python_scripts/gallery_sensor.py`.
2. Add `sensor-example.yaml` to your Home Assistant config under `command_line`.
3. Add either `dashboard-example.yaml` (image only) or
   `dashboard-example-image-text.yaml` (image + text) to your Lovelace dashboard.
4. Restart Home Assistant or reload the YAML sections you use.

## Where to store images

Store PNG files in this structure:

- `/config/www/photo_rotation/person_a/home/`
- `/config/www/photo_rotation/person_a/work/`
- `/config/www/photo_rotation/person_a/shopping/`
- `/config/www/photo_rotation/person_a/outside/`
- `/config/www/photo_rotation/person_a/sleep/`

Use the same pattern for additional profiles (for example `person_b`).
