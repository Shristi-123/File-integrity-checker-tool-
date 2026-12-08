# SHA-256 File Integrity Checker

A simple two-file integrity checker. Both versions calculate SHA-256 hashes and tell you whether the file contents match.

## Browser frontend

Open `index.html` in a modern browser. Choose or drop one file into each box, then click **Calculate both hashes**. The files are processed locally in your browser.

## Python desktop version

Requires Python 3 with Tkinter (included with most standard Python installations). From this folder, run:

```sh
python sha256_file_integrity_checker.py
```

Choose both files and click **Calculate both SHA-256 hashes**. The app displays both hashes and the comparison result.
