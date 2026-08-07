import streamlit as st

from config.settings import APP_NAME
from config.settings import APP_VERSION
from src.ui.styles import load_css
from src.ui.components import *

from src.controllers.dashboard_controller import DashboardController
from src.controllers.session_manager import SessionManager
from src.controllers.control_panel import ControlPanel
from src.visualization.training_dashboard import TrainingDashboard
from src.visualization.pde_dashboard import PDEDashboard


from src.explainability.xai_dashboard import XAIDashboard
from src.visualization.loss_plot import LossPlot
from src.visualization.training_points import TrainingPoints
from src.controllers.training_manager import TrainingManager
from src.visualization.quantum_dashboard import QuantumDashboard
from src.visualization.comparison_dashboard import ComparisonDashboard
from src.visualization.error_dashboard import ErrorDashboard
from src.explainability.feature_dashboard import FeatureDashboard


# ---------------------------------------------------
# Page Configuration
# ---------------------------------------------------

st.set_page_config(
    page_title=APP_NAME,
    page_icon="⚛️",
    layout="wide",
    initial_sidebar_state="expanded"
)
load_css()
SessionManager.initialize()
TrainingManager.initialize()

controller = DashboardController()

controls = ControlPanel.render()


# ---------------------------------------------------
# Session State
# ---------------------------------------------------

if "page_loaded" not in st.session_state:
    st.session_state.page_loaded = True


# ---------------------------------------------------
# Sidebar
# ---------------------------------------------------




# ---------------------------------------------------
# Header
# ---------------------------------------------------

st.title(APP_NAME)

st.caption("Quantum Assisted Physics Informed Neural Networks")


# ---------------------------------------------------
# Dashboard Sections
# ---------------------------------------------------

tab1, tab2, tab3, tab4, tab5 = st.tabs(
    [
        "Dashboard",
        "Training",
        "Quantum",
        #"Explainability",
        #"Reports"
    ]
)


# ---------------------------------------------------
# Dashboard
# ---------------------------------------------------

with tab1:

    section_title("Project Overview")

    c1, c2, c3, c4 = st.columns(4)

    with c1:

        st.metric(

            "Model",

            controls["model"]

        )

    with c2:

        st.metric(

            "Epochs",

            controls["epochs"]

        )

    with c3:

        st.metric(

            "Learning Rate",

            controls["learning_rate"]

        )

    with c4:

        st.metric(

            "Qubits",

            controls["qubits"]

        )

    st.divider()

    st.plotly_chart(

        TrainingPoints.create(

            controller.get_training_points()

        ),

        use_container_width=True,

        key="training_points"

    )
    
    if st.session_state.training_finished:

        st.divider()

        if controls["model"] == "Classical PINN":

            PDEDashboard.render(
                st.session_state.classical_model
            )

        else:

            PDEDashboard.render(
                st.session_state.quantum_model
            )


# ---------------------------------------------------
# Training
# ---------------------------------------------------

with tab2:

    section_title("Training")

    progress_bar = st.progress(
        st.session_state.progress
    )

    epoch_text = st.empty()

    if controls["run"]:

        st.session_state.training_started = True

        st.session_state.training_finished = False

        progress_bar.progress(5)

        epoch_text.info("Preparing Training...")

        with st.spinner("Initializing Model..."):

            if controls["model"] == "Classical PINN":

                model, results = controller.train_classical(
                    epochs=controls["epochs"],
                    lr=controls["learning_rate"]
                )

            else:

                model, results = controller.train_quantum(
                    epochs=200,
                    lr=controls["learning_rate"],
                    qubits=controls["qubits"]
                )
                
                print("=" * 60)
                print("Quantum Training Finished")
                print(type(model))
                print(results)
                print("=" * 60)

        progress_bar.progress(100)

        epoch_text.success("Training Completed")

        st.session_state.training_finished = True

        st.session_state.training_results = results

        if st.session_state.training_finished:

            results = st.session_state.training_results

            # Always preserve trained models

            if controls["model"] == "Classical PINN":

                st.session_state["classical_model"] = model
                st.session_state["classical_results"] = results

            if controls["model"] == "Quantum PINN":

                print("Saving Quantum Model...")

                st.session_state["quantum_model"] = model
                st.session_state["quantum_results"] = results

                st.session_state["training_finished"] = True

            c1, c2, c3 = st.columns(3)

            with c1:
                st.metric(
                    "Final Loss",
                    f"{results['final_loss']:.6f}"
                )

            with c2:
                st.metric(
                    "Training Time",
                    f"{results['training_time']:.2f} sec"
                )

            with c3:
                st.metric(
                    "Epochs",
                    controls["epochs"]
                )

            st.divider()

            TrainingDashboard.render(results)

        else:

            st.info("Press 'Run Training' to start.")


# ---------------------------------------------------
# Quantum
# ---------------------------------------------------

with tab3:

    model = st.session_state.get("quantum_model")

    if model is not None:

        QuantumDashboard.render(
            model,
            controls
        )

        st.divider()

        PDEDashboard.render(model)

    else:

        st.info("Train Quantum PINN first.")


# ---------------------------------------------------
# Explainability
# ---------------------------------------------------





# ---------------------------------------------------
# Reports
# ---------------------------------------------------

