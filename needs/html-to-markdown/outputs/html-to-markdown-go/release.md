# Release 4.2

## What’s new

- Faster start-up
- New `--quiet` flag
  
  It hides progress bars.
- Smaller images

## Timings

Task4.14.2 Cold start820 ms410 msWarm start95 ms90 msExport | CSV2.1 s1.8 s

#### Upgrading

```python
def upgrade(path):
    if not path.exists():
        return None

    return path.read_text()
```

Thanks to [mira\_k](https://example.com/u/mira_k).