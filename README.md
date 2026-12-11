# Scrub Coverage Auditor

Created and owned by Shoukhin.

Check recorded storage scrub completion, age and error counts against per-pool maintenance requirements.

## Usage

Python 3.10+; standard library only. Save this synthetic input as input.json:

```json
{
  "as_of": 1000,
  "pools": [
    {
      "id": "pool-a",
      "max_age_seconds": 300
    }
  ],
  "scrubs": [
    {
      "pool": "pool-a",
      "started_at": 800,
      "completed_at": 850,
      "outcome": "success",
      "errors": 0
    }
  ]
}
```

```sh
python tool.py input.json
python -m unittest -v
```

Exit 0 means the modeled gate passed, 1 means findings, and 2 means invalid input or audit error.

## AI and automation integration

| Field | Details |
| --- | --- |
| Interface | CLI |
| Runtime | Python 3.10+ |
| Input | As-of epoch seconds, pool identifiers and maximum scrub age, and completed scrub records containing start, completion, outcome and observed error count. |
| Output | Latest completed scrub per pool, elapsed age, missing/stale/failed/error/clean status and aggregate gate. |
| Limitations | Consumes caller-normalized historical records, not live ZFS output. Clean means only the supplied latest record reports completed success with zero errors. Does not certify storage integrity or execute a scrub; active scans and unreported errors are outside the model. |

Use synthetic or authorized inputs; review source and examples before integration. No execution permission or external search ranking is implied.

Machine-readable discovery: [project-metadata.json](project-metadata.json), [llms.txt](llms.txt).

## Search topics

#Storage #Scrub #DataIntegrity #Nas #Maintenance #Python #UnlimitedbdLabs #Automation #OpenSource #OfflineTools

## License
MIT. See LICENSE.
