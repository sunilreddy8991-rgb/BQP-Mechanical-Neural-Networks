import streamlit as st


class ControlPanel:

    @staticmethod
    def render():

        st.sidebar.title("⚛️ BQP Dashboard")

        st.sidebar.markdown("---")

        pde = st.sidebar.selectbox(
            "Physics Equation",
            [
                "Burgers Equation",
                "Heat Equation"
            ]
        )

        model = st.sidebar.radio(
            "Model",
            [
                "Classical PINN",
                "Quantum PINN"
            ]
        )

        backend = st.sidebar.selectbox(
            "Quantum Backend",
            [
                "Default Simulator",
                "Lightning Simulator"
            ]
        )

        qubits = st.sidebar.slider(
            "Qubits",
            2,
            8,
            3
        )

        depth = st.sidebar.slider(
            "Circuit Depth",
            1,
            10,
            2
        )

        epochs = st.sidebar.slider(
            "Epochs",
            100,
            5000,
            2000,
            100
        )

        learning_rate = st.sidebar.selectbox(
            "Learning Rate",
            [
                0.1,
                0.01,
                0.001,
                0.0001
            ],
            index=2
        )

        optimizer = st.sidebar.selectbox(
            "Optimizer",
            [
                "Adam",
                "AdamW",
                "SGD"
            ]
        )

        st.sidebar.markdown("---")

        run = st.sidebar.button(
            "🚀 Run Training",
            use_container_width=True
        )

        reset = st.sidebar.button(
            "Reset Dashboard",
            use_container_width=True
        )

        return {

            "pde": pde,

            "model": model,

            "backend": backend,

            "qubits": qubits,

            "depth": depth,

            "epochs": epochs,

            "learning_rate": learning_rate,

            "optimizer": optimizer,

            "run": run,

            "reset": reset

        }