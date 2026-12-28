Installing the logger


Installing the logger
=====================

The logger runs on **any** board with a *serial* port. Read the [board list](https://example.com/boards?type=serial&page=2 "https://example.com/boards?type=serial&page=2") first.

Steps
-----

1. Flash the firmware
   * Hold the reset button
   * Run the flasher
     + Wait for the green light
2. Connect the sensor
3. Open the console

### Flashing from a terminal

```
flash --port /dev/ttyUSB0 \
  --image logger_v2.bin
# wait for "done"
```

Use `flash --help` for the rest. See also [the error codes](/docs/errors "Error codes").
