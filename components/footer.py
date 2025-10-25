import streamlit as st

def render_footer():
    st.markdown("---")
    st.markdown(
        """
        <div style="text-align: center; padding: 10px 0;">
            <h3 style="margin: 0; font-size: 1.1em;">👩‍💻 Made with ❤️ by Megha Roy</h3>
        </div>
        """,
        unsafe_allow_html=True
    )