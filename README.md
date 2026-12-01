# Unstruct2Struct

A Streamlit workspace by Vaibhav MS for turning rough notes, requirements and Python source into reusable documents. [Hosted app](https://unstruct2struct.streamlit.app/)

| Transformation | Processing | Result |
| --- | --- | --- |
| Organize notes | Local | Original points grouped by existing headings |
| Format Python | Local (Ruff) | Reformatted source with a downloadable Python file |
| Python outline | Local | Imports and qualified definitions with line numbers |
| Action plan | Groq | Goal, steps, deliverables and estimated time |
| Project blueprint | Groq | Audience, proposed solution, features, stack and MVP |
| Requirements checklist | Groq | Tasks and completion status |
| AI summary | Groq | Titled sections with supporting points |

Local modes run on the Streamlit server without a model request. Python source is parsed and never executed. AI modes send the submitted source to Groq and validate the response against the selected schema. Changing export format or downloading the last result uses no model calls. The last result is held in the Streamlit session.

## Run locally

Use Python 3.11 or newer. From this directory:

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
streamlit run app.py
```

For AI modes, configure `GROQ_API_KEY` in the environment, in an untracked `.streamlit/secrets.toml`, or in the hosted app's Streamlit Secrets. Local modes work without credentials.

## Verify

```sh
python -m unittest discover -s tests
```
