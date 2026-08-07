import streamlit as st
import numpy as np
import plotly.graph_objects as go


class XAIDashboard:

    @staticmethod
    def heatmap(data, title):

        if data is None:
            return

        if hasattr(data, "numpy"):
            data = data.numpy()

        fig = go.Figure(

            data=[

                go.Heatmap(

                    z=data,

                    colorscale="Turbo"

                )

            ]

        )

        fig.update_layout(

            title=title,

            template="plotly_white",

            height=350

        )

        st.plotly_chart(

            fig,

            use_container_width=True,

            key=title

        )

    @staticmethod
    def histogram(data, title):

        if data is None:
            return

        if hasattr(data, "numpy"):
            data = data.numpy()

        fig = go.Figure()

        fig.add_trace(

            go.Histogram(

                x=data.flatten(),

                nbinsx=40

            )

        )

        fig.update_layout(

            title=title,

            template="plotly_white",

            height=300

        )

        st.plotly_chart(

            fig,

            use_container_width=True,

            key=title + "_hist"

        )

    @staticmethod
    def render():

        st.header("Explainability Analysis")

        classical = st.session_state.get("classical_model")

        quantum = st.session_state.get("quantum_model")

        if classical is None or quantum is None:

            st.info("Train both Classical PINN and Quantum PINN first.")

            return

        c_features = classical.get_feature_maps()

        q_features = quantum.get_feature_maps()

        st.subheader("Figure 3 : Classical PINN")

        c1, c2 = st.columns(2)

        with c1:

            XAIDashboard.heatmap(

                c_features["layer2"],

                "PINN Layer 2"

            )

        with c2:

            XAIDashboard.heatmap(

                c_features["layer3"],

                "PINN Layer 3"

            )

        st.divider()

        st.subheader("Figure 3 : Quantum PINN")

        c1, c2 = st.columns(2)

        with c1:

            XAIDashboard.heatmap(

                q_features["quantum"],

                "Quantum Layer"

            )

        with c2:

            XAIDashboard.heatmap(

                q_features["layer2"],

                "Quantum Layer 3"

            )

        st.divider()

        st.subheader("Feature Distribution")

        c1, c2 = st.columns(2)

        with c1:

            XAIDashboard.histogram(

                c_features["layer3"],

                "PINN Features"

            )

        with c2:

            XAIDashboard.histogram(

                q_features["layer2"],

                "Quantum Features"

            )

        st.divider()

        qinfo = quantum.quantum.get_circuit_info()

        st.subheader("Quantum Circuit")

        c1, c2, c3 = st.columns(3)

        with c1:

            st.metric(

                "Qubits",

                qinfo["qubits"]

            )

            st.metric(

                "Encoding",

                qinfo["encoding"]

            )

        with c2:

            st.metric(

                "Circuit Layers",

                qinfo["layers"]

            )

            st.metric(

                "Entanglement",

                qinfo["entanglement"]

            )

        with c3:

            st.metric(

                "Parameters",

                qinfo["parameters"]

            )

            st.metric(

                "Measurement",

                qinfo["measurement"]

            )

        st.success("Explainability Analysis Completed")