# PlantCare AI — Demo Code Package

## Important note
This package is a newly created demonstration based on the PlantCare AI screenshots and project description shared in the conversation. It is **not the original team source code** and does not include the original trained AI model or an automatic plant-recognition model.

The app lets a user upload and preview a plant image, select a plant from a small sample list, enter soil moisture, light intensity, and temperature, and receive rule-based care guidance.

## Run locally
1. Install Python 3.10 or newer.
2. Open a terminal in this folder.
3. Install dependencies:

   `pip install -r requirements.txt`

4. Start the app:

   `streamlit run app.py`

5. Open the local URL printed by Streamlit (usually http://localhost:8501).

## Project files
- `app.py` — Streamlit user interface and rule-based analysis.
- `data/plant_care.json` — sample plant care ranges used by the demo.
- `requirements.txt` — Python dependencies.

## Before academic submission
If the instructor expects the exact code used to build the published Streamlit project, replace this demonstration package with the team's original source files from its GitHub repository or development environment. Do not describe this demo as the original trained AI model.
