# assetbudget

AssetBudget turns front-end payload size into an explicit build constraint. Run it against a generated public directory and set limits that match your deployment or performance goals.

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB) ![Runtime](https://img.shields.io/badge/runtime-standard%20library-16A34A) ![License](https://img.shields.io/badge/license-MIT-8B5CF6)

<img src="assets/flow.svg" alt="assetbudget animated workflow" width="100%">

## Features

- Scan common CSS, JavaScript, image, font and WebAssembly assets.
- Report total bytes and the ten largest files.
- Fail with a non-zero exit code when total or per-file budgets are exceeded.
- Emit JSON so CI pipelines can archive or post-process the report.

## Requirements

- Python 3.10 or newer
- No third-party runtime dependencies

## Quick start

```bash
python3 main.py ./public --max-total 800000 --max-file 250000
```

## Tests

```bash
python3 -m unittest discover -s tests -v
```

## Project layout

- `main.py` — application and command-line interface
- `tests/test_main.py` — regression tests
- `assets/flow.svg` — animated workflow illustration

## Contributing

Include a regression test for every new behavior. Keep command output and JSON fields documented.

## License

MIT. See [LICENSE](LICENSE).

---

## More from ERROR404DT

Explore more developer tools, experiments, and projects at [error404dt.ir](https://error404dt.ir).
