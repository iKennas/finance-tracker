# finance-tracker

Import a bank CSV, get your transactions auto-categorized, see where the money
goes, and get a few plain-English budget suggestions. The categorizer is a fast
keyword ruleset first; anything it can't place is sent to an LLM (if a key is
configured), so you only pay for the hard cases.

## Backend

```bash
cd server
pip install -r requirements.txt
uvicorn app.main:app --reload
```

- `POST /import` – multipart CSV upload, returns categorized transactions
- `GET  /summary` – spend per category for the imported set
- `GET  /suggestions` – budget tips based on the last month vs the previous one

## Frontend

```bash
cd web
npm install
npm run dev
```

CSV is expected to have `date,description,amount` columns (amount negative for
spend). Most banks' exports map cleanly; tweak `parse.py` if yours doesn't.

## License

MIT
