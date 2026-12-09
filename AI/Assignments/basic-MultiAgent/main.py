
import streamlit as st
from graph import build_graph


st.set_page_config(
    page_title="AI Multi-Agent Code Review",
    page_icon=":robot_face:",
    layout="wide"
)


st.title("AI Multi-Agent Code Review System")

st.write("Upload a Python file to start the code review.")


uploaded_file = st.file_uploader(
    "Choose a Python file",
    type=["py", "java", "js", "c", "cpp", "cs"]
)


if uploaded_file is not None:

   
    code = uploaded_file.getvalue().decode("utf-8")

    st.success(f"Uploaded: {uploaded_file.name}")


    if st.button("Analyze Code", type="primary"):

        if not code.strip():
            st.error("Uploaded file is empty.")

        else:
            try:
                with st.spinner("Running LangGraph agents..."):

                    app = build_graph()

                    initial_state = {
                        "code": code,
                        "analysis": "",
                        "bugs": "",
                        "security": "",
                        "optimization": "",
                        "final_report": ""
                    }

                    result = app.invoke(initial_state)

               
                st.subheader("Code Analysis")
                st.write(result["analysis"])

                st.subheader("Bug Detection")
                st.write(result["bugs"])

                st.subheader("Security Review")
                st.write(result["security"])

                st.subheader("Code Optimization")
                st.write(result["optimization"])

            
                report = result["final_report"]

                st.subheader("Final Code Review Report")
                
                st.markdown(report)
                st.download_button(
                    label="Download Review Report",
                    data=report,
                    file_name="review_report.txt",
                    mime="text/plain"
                )

                st.success("Code review completed successfully!")

            except Exception as error:
                st.error(f"Review failed: {error}")

else:
    st.info("Upload a Python file to begin.")
