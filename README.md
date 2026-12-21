# linux-page-size

Convert memory page counts to bytes and MiB for Linux diagnostics.

For /proc/PID/statm pass the field in pages and the page size from `getconf PAGESIZE`. Use the corresponding huge page size for HugePages counters.

## Try it

Requires Python 3.10+ with no third-party packages. Run from the downloaded repository.

```sh
python3 linux-page-size.py 4096 4096
```

```text
16777216 bytes (16.000 MiB)
```

## JSON Lines

Write exact page and byte counts as newline-delimited JSON for use in scripts. The default text output stays unchanged.

```sh
python3 linux-page-size.py --jsonl 4096 4096
```

First output record

```json
{"pages": 4096, "page_bytes": 4096, "total_bytes": 16777216}
```

## Test

Run `python3 test_cli.py` to check the command line examples.
