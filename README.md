# Health Topic Lookup

Find a MedlinePlus reference by typing a topic into a browser or terminal. The interface uses a small set of topic matches.

**Python · Flask**

## How it works

The topic patterns and reference links live in `src/chatbot.py`. Flask serves a web interface and accepts questions at `POST /get_response`.

## Run locally

Activate a Python virtual environment and run the web interface locally.

```powershell
python -m pip install -r requirements.txt
python app.py
```

## Example searches

| Query | Expected behavior |
|---|---|
| common cold | Return the matching MedlinePlus topic. |
| flu | Recognize a common synonym for influenza. |
| Compare the common cold and influenza | Look for both topic references. |

The [test suite](tests/test_chatbot.py) exercises matching and web responses with local examples.

## What to check

Open `http://127.0.0.1:5000` and try “Compare the common cold and influenza”. Compare the returned link with the result from `python run_chatbot.py`.

## Verification

Run from the project root.

```powershell
python -m unittest discover -s tests -v
```

## Scope and limitations

The project is a reference navigation exercise. It does not diagnose conditions or provide individualized advice. Avoid entering personal health details.
