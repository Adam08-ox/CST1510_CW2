# <Your app name>

<Two sentences: what your app does and who it is for.>

**Data:** COVID-19 totals for every country, from the disease.sh API: https://disease.sh/v3/covid-19/countries

## Run it

```
python -m pip install -r requirements.txt
python fetch_data.py        # get the data from the API
python load_data.py         # put it in the database
streamlit run main.py       # start the app
```

To use the Ask AI page, copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml` and put your key in it (never upload that file).

## Test it

```
python -m pytest
```

There are 11 tests in `tests/test_project.py`. They cover registering and logging in, the database actions (add, update, delete, search) and the AI page (using a fake AI, so no key is needed).

## What is in it

| File | Job |
|---|---|
| `fetch_data.py` | gets the data from the API |
| `load_data.py` | copies it into the database |
| `main.py`, `pages/` | the Streamlit app |
| `app_model/` | the code: database, users, data, login state, AI |
| `tests/` | the pytest tests |
