import streamlit as st
import pandas as pd
from database import init_db, get_all_records
from pdf_generator import generate_certificate

# Initialize DB on first run
init_db()

st.set_page_config(page_title="Certificate Generator", page_icon="🎓", layout="wide")

# --- UI: Dashboard Header ---
st.title("🎓 Automated Certificate System")
st.markdown("Easily manage participants and generate print-ready training certificates.")
st.markdown("---")

# Fetch Data
records_df = get_all_records()

# --- UI: Quick Metrics ---
m1, m2, m3 = st.columns(3)
m1.metric(label="Total Participants", value=len(records_df))
m2.metric(label="Companies Enrolled", value=records_df['company'].nunique())
m3.metric(label="Recurrent Trainings", value=len(records_df[records_df['training_type'] == 'Recurrent']))

st.markdown("<br>", unsafe_allow_html=True)

# --- UI: Data Table Section ---
st.subheader("📋 Participant Records")

# Wrap the table inside a visual border card
with st.container(border=True):
    cols = st.columns((1, 2, 2, 2, 2, 2, 2))
    headers = ["ID", "Name", "Company", "Dept", "Type", "Date", "Action"]
    for col, header in zip(cols, headers):
        col.write(f"**{header}**")

    st.divider() # Add a subtle line under headers

    for index, row in records_df.iterrows():
        cols = st.columns((1, 2, 2, 2, 2, 2, 2))
        cols[0].write(str(row['id']))
        cols[1].write(row['name'])
        cols[2].write(row['company'])
        cols[3].write(row['department'])
        
        # Add a colored highlight for Recurrent training
        if row['training_type'] == "Recurrent":
            cols[4].markdown("🔄 **Recurrent**")
        else:
            cols[4].write(row['training_type'])
            
        cols[5].write(row['training_date'])
        
        with cols[6]:
            if st.button("Generate", key=f"btn_{row['id']}", use_container_width=True):
                st.session_state['selected_record'] = row.to_dict()
                st.session_state.pop('pdf_bytes', None) 

# --- UI: Certificate Generation Section ---
if 'selected_record' in st.session_state:
    record = st.session_state['selected_record']
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Wrap generation tools in a highlighted container box
    with st.container(border=True):
        st.subheader(f"⚙️ Generate Certificate: {record['name']}")
        st.write(f"**Training Type:** {record['training_type']} | **Date:** {record['training_date']}")
        
        selected_modules = []
        if record['training_type'] == "Recurrent":
            st.info("ℹ️ Recurrent training requires specific modules to be printed on the certificate.")
            selected_modules = st.multiselect(
                "Select completed modules:",
                ["Air Law", "Aircraft Systems", "Navigation", "Meteorology", "Safety Procedures"]
            )
        
        st.markdown("---")
        
        # Step 1: Prepare Button
        if st.button("1. Confirm Details & Prepare Certificate", type="primary"):
            st.session_state['pdf_bytes'] = generate_certificate(record, selected_modules)
            st.success("✅ Certificate prepared successfully! Ready for download.")

        # Step 2: Download Button
        if 'pdf_bytes' in st.session_state:
            st.download_button(
                label="📄 2. Download Final PDF",
                data=st.session_state['pdf_bytes'],
                file_name=f"{record['name'].replace(' ', '_')}_{record['training_type']}_Certificate.pdf",
                mime="application/pdf"
            )