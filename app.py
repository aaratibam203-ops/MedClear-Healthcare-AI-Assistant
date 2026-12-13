import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from datetime import date

st.set_page_config(page_title="MedClear | Healthcare AI", page_icon="🩺", layout="wide", initial_sidebar_state="expanded")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@500;600;700;800&display=swap');
html,body,[class*="css"]{font-family:'DM Sans',sans-serif}
.stApp{background:#0b1420;color:#edf5f7}
[data-testid="stSidebar"]{background:#101f2d;border-right:1px solid #263b4b}
[data-testid="stSidebar"] *{color:#e8f2f5!important}
.block-container{max-width:1500px;padding-top:1.6rem}
h1,h2,h3{font-family:'Manrope',sans-serif;color:#f4fbfc}
.hero{background:linear-gradient(120deg,#123b45,#17394b 55%,#243c50);border:1px solid #315867;padding:25px 28px;border-radius:19px;margin-bottom:22px}
.hero h1{font-size:30px;margin:6px 0}.hero p{color:#b6cbd2;margin:0}
.eyebrow{color:#78d7c7;font-size:11px;letter-spacing:2px;font-weight:800;text-transform:uppercase}
.metric{background:#122535;border:1px solid #294556;border-radius:15px;padding:17px;min-height:110px}
.metric-label{color:#9eb8c3;font-size:11px;text-transform:uppercase;letter-spacing:1px;font-weight:700}
.metric-value{font-family:'Manrope';font-size:28px;font-weight:800;color:#f2fbfc;margin-top:8px}
.metric-note{font-size:12px;color:#71d8bd;margin-top:3px}
.panel{background:#122535;border:1px solid #294556;border-radius:16px;padding:18px}
.muted{color:#9eb5c0;font-size:13px}
div[data-testid="stButton"] button{border-radius:10px;border:1px solid #397568;background:#17695f;color:white;font-weight:700}
div[data-testid="stButton"] button:hover{background:#208477;color:white}
hr{border-color:#294556}
.stTabs [data-baseweb="tab"]{color:#b7cbd2}
[data-testid="stFileUploader"]{background:#102433;border-radius:12px}
</style>
""", unsafe_allow_html=True)

if "page" not in st.session_state: st.session_state.page="Overview"
if "chat" not in st.session_state: st.session_state.chat=[]

# Illustrative demo data
records = pd.DataFrame({
    "Record ID":["REC-2401","REC-2402","REC-2403","REC-2404","REC-2405"],
    "Document":["Blood Test Report","Discharge Summary","Prescription Copy","Lipid Profile","General Checkup"],
    "Date":["12 Dec 2026","04 Dec 2026","29 Nov 2026","15 Nov 2026","02 Nov 2026"],
    "Status":["Reviewed","Reviewed","Pending review","Reviewed","Reviewed"],
    "Language":["English","English","Hindi","English","English"]
})

with st.sidebar:
    st.markdown("## 🩺 MedClear")
    st.caption("YOUR HEALTH INFORMATION, SIMPLIFIED")
    st.markdown("---")
    nav=["Overview","AI Health Assistant","Report Analyzer","Image & OCR Reader","Health Summary","My Health Records","Appointment Prep","History","Settings"]
    for p in nav:
        if st.button(("▣  " if st.session_state.page==p else "　")+p,key="nav_"+p,use_container_width=True):
            st.session_state.page=p
    st.markdown("---")
    st.markdown("**Workspace**")
    st.caption("Personal health dashboard")
    st.markdown("<span style='color:#71d8bd'>●</span> Demo workspace active",unsafe_allow_html=True)
    st.caption("Privacy-first interface prototype")

page=st.session_state.page
st.markdown(f"<div class='eyebrow'>MEDCLEAR / {page.upper()}</div>",unsafe_allow_html=True)

def header(title,sub):
    st.markdown(f"<div class='hero'><div class='eyebrow'>HEALTHCARE AI ASSISTANT</div><h1>{title}</h1><p>{sub}</p></div>",unsafe_allow_html=True)
def metric(label,value,note):
    st.markdown(f"<div class='metric'><div class='metric-label'>{label}</div><div class='metric-value'>{value}</div><div class='metric-note'>{note}</div></div>",unsafe_allow_html=True)

if page=="Overview":
    header("Your health, made easier to understand","A clear space to organize health documents, understand reports, and prepare for care conversations.")
    c1,c2,c3,c4=st.columns(4)
    with c1: metric("Health records","05","Your saved documents")
    with c2: metric("Reports reviewed","04","Demo workspace")
    with c3: metric("Languages","12+","Interface concept")
    with c4: metric("Next appointment","—","Add your appointment")
    left,right=st.columns([1.3,1])
    with left:
        st.markdown("### Recent activity")
        st.dataframe(records,use_container_width=True,hide_index=True)
    with right:
        st.markdown("### Quick actions")
        for label,target in [("✦ Ask the AI assistant","AI Health Assistant"),("▤ Analyze a health report","Report Analyzer"),("⌕ Read a report image","Image & OCR Reader"),("＋ Prepare for appointment","Appointment Prep")]:
            if st.button(label,use_container_width=True): st.session_state.page=target; st.rerun()
    st.info("MedClear is an information-organizing prototype. It does not diagnose conditions, prescribe treatment, or replace a qualified healthcare professional.")

elif page=="AI Health Assistant":
    header("AI Health Assistant","Ask general health-information questions and turn complex information into easier language.")
    st.info("Demo chat only. Do not use this prototype for emergencies, diagnosis, or treatment decisions.")
    for role,msg in st.session_state.chat:
        with st.chat_message(role): st.markdown(msg)
    prompt=st.chat_input("Ask a general health-information question...")
    if prompt:
        st.session_state.chat.append(("user",prompt))
        response=("I can help explain general health terminology and suggest questions to discuss with a qualified healthcare professional. "
                  "This demo does not connect to a medical AI model, so it cannot assess your personal condition. "
                  "If you are experiencing severe or urgent symptoms, seek immediate medical care.")
        st.session_state.chat.append(("assistant",response))
        st.rerun()
    if st.button("Clear conversation"): st.session_state.chat=[]; st.rerun()
    st.markdown("### Try asking")
    st.caption("What does a CBC test measure?  ·  Explain common report abbreviations  ·  What questions can I ask my doctor?")

elif page=="Report Analyzer":
    header("Understand your health reports","Upload a report and preview a simplified, organized report-review experience.")
    uploaded=st.file_uploader("Upload report (PDF, JPG, PNG)",type=["pdf","jpg","jpeg","png"])
    lang=st.selectbox("Preferred explanation language",["English","Hindi","Kannada","Tamil","Telugu","Bengali","Marathi","Spanish","French"])
    if uploaded:
        st.success(f"File selected: {uploaded.name} · {uploaded.size/1024:.1f} KB")
        if uploaded.type.startswith("image/"): st.image(uploaded,caption="Uploaded report preview",use_container_width=True)
        st.warning("The file is selected for UI preview. This prototype does not extract or interpret medical results.")
        if st.button("Generate sample report overview"):
            st.markdown("### Sample overview")
            st.markdown(f"<div class='panel'><h3>Report overview · {lang}</h3><p class='muted'>A real connected version would extract report text, identify sections and explain terms in plain language. No medical values have been interpreted in this demo.</p><ul><li>Document type: Uploaded health report</li><li>Key sections: To be extracted by connected OCR / document processing</li><li>Follow-up: Review the original report with your clinician</li></ul></div>",unsafe_allow_html=True)
    else:
        st.markdown("<div class='panel'><h3>What you'll see here</h3><p class='muted'>Document preview · Key terms · Plain-language explanations · Questions to discuss with your clinician · Downloadable summary</p></div>",unsafe_allow_html=True)

elif page=="Image & OCR Reader":
    header("Image & OCR reader","A dedicated interface for reading text from report photos and scanned documents.")
    col1,col2=st.columns([1,1])
    with col1:
        image_file=st.file_uploader("Choose a report image",type=["png","jpg","jpeg"],key="ocr_image")
        camera=st.camera_input("Or capture a report with your camera")
        chosen=image_file or camera
        if chosen: st.image(chosen,caption="Image ready for processing",use_container_width=True)
    with col2:
        st.markdown("### Extracted text preview")
        st.text_area("OCR output (demo)",value="Your extracted report text will appear here after OCR is connected.",height=180,disabled=True)
        st.selectbox("Output language",["English","Hindi","Kannada","Tamil","Telugu"])
        st.button("✦ Extract & simplify text",use_container_width=True,disabled=chosen is None)
        st.caption("OCR processing is a placeholder in this UI-only build.")

elif page=="Health Summary":
    header("Personal health summary","A clean, shareable overview of the information you choose to organize.")
    c1,c2=st.columns(2)
    with c1:
        st.markdown("### Basic information")
        name=st.text_input("Name","Your name")
        age=st.number_input("Age",0,120,24)
        blood=st.selectbox("Blood group",["Not provided","A+","A-","B+","B-","AB+","AB-","O+","O-"])
        allergies=st.text_input("Allergies (optional)","Not provided")
    with c2:
        st.markdown("### Notes")
        conditions=st.text_area("Conditions / health notes (optional)",height=100)
        medications=st.text_area("Current medicines (optional)",height=100,help="Enter only information already provided by your healthcare professional.")
        emergency=st.text_input("Emergency contact (optional)")
    summary=pd.DataFrame({"Field":["Name","Age","Blood group","Allergies","Health notes","Current medicines","Emergency contact"],"Details":[name,age,blood,allergies,conditions,medications,emergency]})
    st.markdown("### Summary preview")
    st.dataframe(summary,use_container_width=True,hide_index=True)
    st.download_button("⬇ Download my summary",summary.to_csv(index=False).encode(),"medclear_health_summary.csv","text/csv")

elif page=="My Health Records":
    header("My health records","A single place to view and organize your uploaded health documents.")
    st.markdown("### Document library")
    st.dataframe(records,use_container_width=True,hide_index=True)
    newfile=st.file_uploader("Add a health document",type=["pdf","png","jpg","jpeg"],key="records_upload")
    if newfile:
        st.success(f"{newfile.name} is ready to add in this session.")
        st.caption("Persistent secure storage is not configured in this UI prototype.")
    st.markdown("### Record categories")
    a,b,c=st.columns(3)
    with a: metric("Lab reports","03","Blood tests and profiles")
    with b: metric("Clinical notes","01","Visit and discharge notes")
    with c: metric("Other documents","01","Additional records")

elif page=="Appointment Prep":
    header("Prepare for your appointment","Organize concerns and questions before speaking with your healthcare professional.")
    doctor=st.text_input("Doctor / clinic name (optional)")
    appt_date=st.date_input("Appointment date",value=date.today())
    reason=st.text_area("What would you like to discuss?",height=110)
    questions=st.text_area("Questions for your clinician",placeholder="1. What does this result mean for me?\n2. Are any follow-up tests needed?",height=130)
    bring=st.multiselect("What will you bring?",["Recent lab reports","Previous prescriptions","Discharge summary","Current medicine list","Insurance / ID documents"])
    prep=pd.DataFrame({"Item":["Doctor / clinic","Appointment date","Discussion notes","Questions","Documents to bring"],"Details":[doctor,str(appt_date),reason,questions,", ".join(bring)]})
    st.download_button("⬇ Download appointment checklist",prep.to_csv(index=False).encode(),"appointment_prep.csv","text/csv")
    st.caption("Use this checklist to support—not replace—the conversation with your clinician.")

elif page=="History":
    header("Your activity history","Review recent actions in this demo workspace.")
    history=pd.DataFrame({"Activity":["Opened health dashboard","Viewed sample blood test record","Selected report for preview","Created appointment checklist"],"Date":["Today","12 Dec 2026","11 Dec 2026","10 Dec 2026"],"Status":["Completed","Viewed","Demo only","Ready"]})
    st.dataframe(history,use_container_width=True,hide_index=True)
    st.caption("Activity is sample data and is not stored on a server.")

elif page=="Settings":
    header("Settings & preferences","Customize the MedClear interface and language preferences.")
    st.markdown("### Profile")
    st.text_input("Display name","MedClear User")
    st.text_input("Email address","")
    st.markdown("### Preferences")
    st.selectbox("Default language",["English","Hindi","Kannada","Tamil","Telugu","Bengali"])
    st.selectbox("Date format",["DD/MM/YYYY","MM/DD/YYYY","YYYY-MM-DD"])
    st.toggle("Show privacy reminders",value=True)
    st.toggle("Enable activity history",value=True)
    st.markdown("### Privacy & safety")
    st.info("This prototype does not upload files to an AI service or save health information to a database. Avoid entering real sensitive health details in this demo.")
    if st.button("Save preferences"): st.success("Preferences saved for this session.")

st.markdown("<hr><div style='display:flex;justify-content:space-between;color:#7894a2;font-size:12px'><span>© 2026 MedClear · Healthcare AI UI Prototype</span><span>Demo only · Not for diagnosis or treatment</span></div>",unsafe_allow_html=True)
