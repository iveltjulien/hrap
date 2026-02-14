import streamlit as st
import pandas as pd
from utils.parser import extract_docx,extract_pdf,extract_text
from utils.scorer import calculate_match_score
from utils.skills_extractor import SkillExtrator

st.set_page_config(page_title="HRAP - Resume Screener",layout="wide")
st.title("📄 HRAP - Resume Screening Tool")

#load skills extractor
extractor = SkillExtrator("data/skills_taxonomy.json")

#Job description input
jd_text =  st.text_area("Paste the job description here",height=250)

#Extract Job skills button
if st.button("Extract Job Skills"):
    job_skills = extractor.extract_skills(jd_text)
    st.write("Detected Skills:", job_skills)

#Resume Upload

uploaded_files = st.file_uploader(
    "Upload Resume:",
    type = ["pdf","text","docx"],
    accept_multiple_files=True
)

#Screening

if st.button("Screen Resumes",type ="primary"):
    if not jd_text:
        st.warning("Please enter ajob description")
        st.stop()
    job_skills = extractor.extract_skills(jd_text)
    results = []
    for file in uploaded_files:
        if file.type == "application/pdf":
            text = extract_pdf(file)
        elif file.type == "application/vnd.openxmlformats-officedocument.wordprocessingml.document":
            text = extract_docx(file)
        elif file.type == "text/plain":
            text = extract_text(file)
        else:
            continue
        candidate_skills = extractor.extract_skills(text)
        score = calculate_match_score(job_skills,candidate_skills)
        results.append({
            "Candidate:" : file.name,
            "Score (%)": score,
            "Matched Skills:":", ".join(candidate_skills)

        })
    if results:
        df = pd.DataFrame(results)
        df = df.sort_values(by= "Score (%)", ascending= False)
        st.dataframe(df)
    else:
        st.warning("No resumes processed.")
