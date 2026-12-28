<div class="header">

# Release 4.2

</div>

## What’s new

- Faster start-up

- New `--quiet` flag

  It hides progress bars.

- Smaller images

## Timings

| Task          | 4.1    | 4.2    |
|---------------|--------|--------|
| Cold start    | 820 ms | 410 ms |
| Warm start    | 95 ms  | 90 ms  |
| Export \| CSV | 2.1 s  | 1.8 s  |

#### Upgrading

``` python
def upgrade(path):
    if not path.exists():
        return None

    return path.read_text()
```

Thanks to [mira_k](https://example.com/u/mira_k).
