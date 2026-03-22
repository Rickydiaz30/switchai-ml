# SwitchAI ML Service

Simple Flask-based service for predicting railcar track assignments.

---

## Run

```bash
pip install flask
python app.py
```

---

## Endpoint

POST /predict

Example:

```json
{
  "destination": "ATL"
}
```

Response:

```json
61
```

---

## Notes

- Currently uses mock logic (hash-based)
- Will be replaced with trained ML model
