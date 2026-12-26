# reservoir-rows

Sample a large CSV without loading the whole file. The tool keeps the header, chooses records without replacement with reservoir sampling, and emits the chosen records in their original order. The seed makes repeat runs reproducible. Uses the Python standard library only.

```sh
python reservoir_rows.py readings.csv -k 25 --seed 7 > subset.csv
```

Pass `-` as the filename to read CSV from stdin. Quoted records may contain commas and line breaks. `-k 0` keeps only the header. If the file is smaller than `k`, all available rows are emitted. Records are sampled by position, so equal input records may both be selected. Memory scales with the selected record count. Run `python -m unittest -v` for tests.
