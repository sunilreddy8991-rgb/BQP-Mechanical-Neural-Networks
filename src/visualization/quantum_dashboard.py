import streamlit as st
import torch


class QuantumDashboard:

    @staticmethod
    def parameter_count(model):

        if model is None:
            return 0

        return sum(
            p.numel()
            for p in model.parameters()
            if p.requires_grad
        )

    @staticmethod
    def render(model, controls):

        st.subheader("Quantum PINN Information")

        c1, c2, c3 = st.columns(3)

        with c1:

            st.metric(
                "Qubits",
                controls["qubits"]
            )

            st.metric(
                "Backend",
                controls["backend"]
            )

        with c2:

            st.metric(
                "Circuit Depth",
                controls["depth"]
            )

            st.metric(
                "Learning Rate",
                controls["learning_rate"]
            )

        with c3:

            st.metric(
                "Optimizer",
                controls["optimizer"]
            )

            st.metric(
                "Trainable Parameters",
                QuantumDashboard.parameter_count(model)
            )

        st.divider()

        st.subheader("Quantum Circuit")

        st.code(
"""
Input (x,t)
      │
      ▼
AngleEmbedding
      │
      ▼
BasicEntanglerLayers
      │
      ▼
Pauli-Z Measurements
      │
      ▼
Classical Neural Network
""",
            language="text"
        )

        st.divider()

        st.subheader("Quantum Circuit Pipeline")

        st.code(
"""
Input (x,t)
      │
      ▼
Angle Embedding
      │
      ▼
Basic Entangler Layers
      │
      ▼
Pauli-Z Measurement
      │
      ▼
Classical Dense Layers
      │
      ▼
Predicted u(x,t)
"""
        )

        st.divider()

        st.subheader("Quantum Hardware")

        st.info(
            "Current Backend : PennyLane Default Qubit Simulator"
        )

        st.success(
            "Architecture Ready for IBM Quantum Runtime Integration"
        )