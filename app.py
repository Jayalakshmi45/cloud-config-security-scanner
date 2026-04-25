import streamlit as st
import json
from scanner import scan_config, calculate_score

# MUST BE FIRST
st.set_page_config(page_title="Cloud Security Scanner", layout="centered")

st.markdown("## 🚀 Scan your cloud configs for security risks")
st.title("🔐 Cloud Configuration Security Scanner")

st.write("Upload a cloud configuration file (JSON) to scan for security issues.")

uploaded_file = st.file_uploader("Upload JSON file", type=["json"])

if uploaded_file is not None:
    config = json.load(uploaded_file)

    # Save temp file
    with open("temp.json", "w") as f:
        json.dump(config, f)

  
    results = scan_config("temp.json")
    score = calculate_score(results)

    st.subheader("🔍 Scan Results")

    if results:
        for r in results:
            if r["severity"] == "HIGH":
                st.error(f"{r['severity']} - {r['issue']} ({r.get('resource','unknown')})")
            elif r["severity"] == "MEDIUM":
                st.warning(f"{r['severity']} - {r['issue']} ({r.get('resource','unknown')})")
            else:
                st.info(f"{r['severity']} - {r['issue']} ({r.get('resource','unknown')})")
    else:
        st.success("✅ No issues found!")

    
    st.subheader("📊 Summary")

    high = sum(1 for r in results if r["severity"] == "HIGH")
    medium = sum(1 for r in results if r["severity"] == "MEDIUM")
    low = sum(1 for r in results if r["severity"] == "LOW")

    st.write(f"🔴 High: {high} | 🟠 Medium: {medium} | 🔵 Low: {low}")

    st.subheader("📊 Security Score")
    st.metric(label="Score", value=f"{score}/100")

    report_data = {
        "findings": results,
        "score": score
    }

    report_json = json.dumps(report_data, indent=4)

    st.download_button(
        label="📥 Download Report",
        data=report_json,
        file_name="security_report.json",
        mime="application/json"
    )