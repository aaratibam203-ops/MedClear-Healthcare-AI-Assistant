# MedClear — Healthcare AI Assistant UI

A fresh Streamlit UI prototype for a healthcare information assistant.

## Pages and features
- Overview dashboard and recent activity
- AI Health Assistant chat interface (demo responses)
- Health Report Analyzer with PDF/image upload preview
- Image & OCR Reader layout with image upload and camera capture
- Multilingual health summary interface and CSV export
- My Health Records document library layout
- Appointment preparation checklist and CSV export
- Activity history and settings

## Run locally
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Deploy
1. Create a new GitHub repository.
2. Upload all files from this folder.
3. In Streamlit Community Cloud, connect the repository.
4. Set the main file path to `app.py`.
5. Deploy.

## Important limitations
This is a UI-first prototype. It does not connect to Groq, an LLM, OCR, a medical records system, or a database. Chat responses and activity/record entries are demo content. File upload is for local session preview only. Do not enter real sensitive health information. It is not a medical device and must not be used for diagnosis, treatment, or emergency decisions. Connect and validate appropriate services, privacy controls, and clinical safety processes before any real-world use.
