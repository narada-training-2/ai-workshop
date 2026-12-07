# Rules for Source Code

- Keep amounts as whole rupiah in `int`. Never use `float` for money.
- Pass the report date in as `as_of`. Never call `date.today()` in a calculation.
- Keep calculations in `metrics.py` free of file access. Only `load.py` reads files.
- Keep `api.py` thin: validate the input, call a report function and return the result. No calculations.
- Think through these cases before changing a calculation: partial payments, several payments, payments after the report date, rows delivered twice and due dates on the report date.
