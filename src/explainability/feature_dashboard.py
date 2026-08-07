import streamlit as st
import numpy as np
import plotly.graph_objects as go


class FeatureDashboard:

    @staticmethod
    def render():

        st.header("Feature Analysis")

        classical = st.session_state.get("classical_prediction")
        quantum = st.session_state.get("prediction")

        if classical is None or quantum is None:

            st.info("Train both Classical PINN and Quantum PINN.")

            return

        c1, c2 = st.columns(2)

        with c1:

            st.subheader("Classical PINN")

            fig = go.Figure(
                data=[
                    go.Heatmap(
                        z=classical,
                        colorscale="Viridis"
                    )
                ]
            )

            fig.update_layout(
                title="Classical Feature Map",
                height=450,
                template="plotly_white"
            )

            st.plotly_chart(
                fig,
                use_container_width=True,
                key="classical_feature"
            )

        with c2:

            st.subheader("Quantum PINN")

            fig = go.Figure(
                data=[
                    go.Heatmap(
                        z=quantum,
                        colorscale="Turbo"
                    )
                ]
            )

            fig.update_layout(
                title="Quantum Feature Map",
                height=450,
                template="plotly_white"
            )

            st.plotly_chart(
                fig,
                use_container_width=True,
                key="quantum_feature"
            )

        st.divider()

        c1, c2 = st.columns(2)

        with c1:

            fig = go.Figure()

            fig.add_trace(

                go.Histogram(

                    x=classical.flatten(),

                    nbinsx=40,

                    name="PINN"

                )

            )

            fig.update_layout(

                title="PINN Feature Distribution",

                template="plotly_white",

                height=400

            )

            st.plotly_chart(

                fig,

                use_container_width=True,

                key="hist_classical"

            )

        with c2:

            fig = go.Figure()

            fig.add_trace(

                go.Histogram(

                    x=quantum.flatten(),

                    nbinsx=40,

                    name="QAPINN"

                )

            )

            fig.update_layout(

                title="Quantum Feature Distribution",

                template="plotly_white",

                height=400

            )

            st.plotly_chart(

                fig,

                use_container_width=True,

                key="hist_quantum"

            )

        st.divider()

        metrics = {

            "Metric": [

                "Mean",

                "Std",

                "Max",

                "Min",

                "Variance"

            ],

            "PINN": [

                np.mean(classical),

                np.std(classical),

                np.max(classical),

                np.min(classical),

                np.var(classical)

            ],

            "QAPINN": [

                np.mean(quantum),

                np.std(quantum),

                np.max(quantum),

                np.min(quantum),

                np.var(quantum)

            ]

        }

        st.dataframe(
            metrics,
            use_container_width=True,
            hide_index=True
        )

        st.success("Feature Analysis Completed")