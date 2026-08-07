import streamlit as st


class SessionManager:

    @staticmethod
    def initialize():

        defaults = {

            # Models
            "classical_model": None,
            "quantum_model": None,

            # Results
            "classical_results": None,
            "quantum_results": None,

            # Predictions
            "classical_prediction": None,
            "prediction": None,

            # Training
            "training_started": False,
            "training_finished": False,
            "training_completed": False,

            # Progress
            "progress": 0,

            # Training Results
            "training_results": None,

            # Page
            "page_loaded": False

        }

        for key, value in defaults.items():

            if key not in st.session_state:

                st.session_state[key] = value

    @staticmethod
    def reset():

        st.session_state.classical_model = None
        st.session_state.quantum_model = None

        st.session_state.classical_results = None
        st.session_state.quantum_results = None

        st.session_state.classical_prediction = None
        st.session_state.prediction = None

        st.session_state.training_started = False
        st.session_state.training_finished = False
        st.session_state.training_completed = False

        st.session_state.training_results = None

        st.session_state.progress = 0