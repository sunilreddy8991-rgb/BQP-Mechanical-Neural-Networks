import streamlit as st


class TrainingManager:

    @staticmethod
    def initialize():

        defaults = {

            "training_started": False,

            "training_finished": False,

            "training_results": None,

            "current_epoch": 0,

            "progress": 0

        }

        for key, value in defaults.items():

            if key not in st.session_state:

                st.session_state[key] = value

    @staticmethod
    def reset():

        st.session_state.training_started = False

        st.session_state.training_finished = False

        st.session_state.training_results = None

        st.session_state.current_epoch = 0

        st.session_state.progress = 0