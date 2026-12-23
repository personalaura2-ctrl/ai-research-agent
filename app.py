
import streamlit as st

from research_agent import generate_research_report


# Page configuration
st.set_page_config(
    page_title="AI Research Agent",
    page_icon="🔬",
    layout="wide"
)


# Application title
st.title("🔬 AI Research Agent")

st.write(
    "Your personal AI research assistant. "
    "Enter a topic and generate a detailed research report."
)

st.divider()


# Sidebar
with st.sidebar:

    st.header("About the Project")

    st.write(
        """
        This application uses a single AI research agent
        powered by CrewAI and Groq.

        The agent searches the internet using DuckDuckGo
        and generates structured research reports.
        """
    )

    st.subheader("Technologies")

    st.write(
        """
        - CrewAI
        - Groq GPT-OSS-120B
        - DuckDuckGo
        - Streamlit
        """
    )


# Main research input
st.subheader("Enter Your Research Topic")

topic = st.text_area(
    "Research Topic",

    placeholder=(
        "Example: Impact of Artificial Intelligence "
        "on modern education"
    ),

    height=120
)


# Generate report button
if st.button(
    "🚀 Generate Research Report",
    type="primary",
    use_container_width=True
):

    if not topic.strip():

        st.warning("Please enter a research topic.")

    else:

        try:

            # Get API key from Streamlit secrets
            api_key = st.secrets["GROQ_API_KEY"]

            # Run research agent
            with st.spinner(
                "Researching your topic... Please wait."
            ):

                report = generate_research_report(
                    topic.strip(),
                    api_key
                )

            # Save report in session
            st.session_state["report"] = report

            st.session_state["topic"] = topic.strip()

            st.success("Research report generated successfully!")

        except KeyError:

            st.error(
                "Groq API key not found. "
                "Please configure Streamlit Secrets."
            )

        except Exception as e:

            st.error(f"An error occurred: {str(e)}")


# Display report
if "report" in st.session_state:

    st.divider()

    st.subheader("📄 Your Research Report")

    st.markdown(st.session_state["report"])

    # Download report
    st.download_button(

        label="⬇️ Download Research Report",

        data=st.session_state["report"],

        file_name="research_report.md",

        mime="text/markdown",

        use_container_width=True
    )
