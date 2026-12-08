import os
import streamlit as st
from dotenv import load_dotenv
from app.data_loader import load_csv, load_sample_csv
from app.agent import answer_question
from app.charts import make_chart

load_dotenv()
st.set_page_config(page_title="LLM Data Analyst Agent", page_icon="📊", layout="wide")
st.title("📊 LLM Data Analyst Agent")
st.caption("Ask questions about CSV or SQLite data in plain English.")

with st.sidebar:
    st.header("Data source")
    source = st.radio("Choose source", ["Sample CSV", "Upload CSV", "Sample SQLite"])
    if source == "Sample CSV":
        sample = st.selectbox("Dataset", ["sales.csv", "employees.csv", "customers.csv"])
        df = load_sample_csv(sample)
        db_path = None
        st.success(f"Loaded {sample} · {len(df)} rows")
    elif source == "Upload CSV":
        uploaded = st.file_uploader("Upload a CSV file", type=["csv"])
        df = load_csv(uploaded) if uploaded else None
        db_path = None
        if df is not None:
            st.success(f"Loaded upload · {len(df)} rows")
    else:
        df = None
        db_path = os.path.join(os.path.dirname(__file__), "data", "sample_analytics.db")
        st.success("Connected to sample SQLite database")

    if "OPENAI_API_KEY" not in os.environ:
        st.warning("Add OPENAI_API_KEY to your .env file to enable AI analysis.")

st.subheader("1. Preview your data")
if source == "Upload CSV" and df is None:
    st.info("Upload a CSV file to continue.")
else:
    preview = df if df is not None else None
    if preview is not None:
        st.dataframe(preview.head(20), use_container_width=True)
    else:
        st.info("SQLite mode selected. Ask a question about the sales, employees, or customers tables.")

st.subheader("2. Ask a question")
question = st.text_input("Your question", placeholder="Example: Which region has the highest total sales?")
if st.button("Analyse", type="primary", disabled=not question.strip() or (df is None and db_path is None)):
    try:
        with st.spinner("Understanding your question and analysing data..."):
            result = answer_question(question, df=df, db_path=db_path)
        st.subheader("3. Answer")
        st.write(result["answer"])
        if result["data"] is not None:
            st.subheader("4. Result")
            st.dataframe(result["data"], use_container_width=True)
            chart = make_chart(result["data"])
            if chart is not None:
                st.subheader("5. Chart")
                st.plotly_chart(chart, use_container_width=True)
            with st.expander("Show generated query/code"):
                st.code(result["code"], language="sql" if db_path else "python")
        st.caption(f"Correction retries used: {result['attempts']}")
    except Exception as exc:
        st.error(str(exc))

with st.expander("Example questions"):
    st.markdown("""
    - What is the total sales?
    - Show total sales by region.
    - Which product has the highest revenue?
    - Show average salary by department. (employees dataset)
    - Which city has the most customers? (customers dataset)
    """)
