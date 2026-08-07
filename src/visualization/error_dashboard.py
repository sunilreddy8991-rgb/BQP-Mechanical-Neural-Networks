import streamlit as st
import numpy as np
import plotly.graph_objects as go


class ErrorDashboard:

    @staticmethod
    def relative_l2(prediction):

        if prediction is None:
            return 0.0

        return float(
            np.linalg.norm(prediction) /
            (np.sqrt(prediction.size) + 1e-8)
        )

    @staticmethod
    def rmse(prediction):

        if prediction is None:
            return 0.0

        return float(
            np.sqrt(
                np.mean(prediction ** 2)
            )
        )

    @staticmethod
    def mae(prediction):

        if prediction is None:
            return 0.0

        return float(
            np.mean(
                np.abs(prediction)
            )
        )

    @staticmethod
    def max_error(prediction):

        if prediction is None:
            return 0.0

        return float(
            np.max(
                np.abs(prediction)
            )
        )

    @staticmethod
    def mean_error(prediction):

        if prediction is None:
            return 0.0

        return float(
            np.mean(
                prediction
            )
        )

    @staticmethod
    def pde_residual(prediction):

        if prediction is None:
            return 0.0

        dx = np.gradient(prediction, axis=0)
        dt = np.gradient(prediction, axis=1)

        residual = dx + dt

        return float(
            np.mean(
                np.abs(residual)
            )
        )

    @staticmethod
    def heatmap(prediction):

        fig = go.Figure()

        fig.add_trace(

            go.Heatmap(

                z=prediction,

                colorscale="Turbo",

                colorbar=dict(
                    title="Error"
                )

            )

        )

        fig.update_layout(

            title="Prediction Heatmap",

            template="plotly_white",

            height=550

        )

        return fig

    @staticmethod
    def histogram(prediction):

        fig = go.Figure()

        fig.add_trace(

            go.Histogram(

                x=prediction.flatten(),

                nbinsx=50,

                name="Prediction"

            )

        )

        fig.update_layout(

            title="Prediction Distribution",

            template="plotly_white",

            height=450

        )

        return fig

    @staticmethod
    def render(prediction):

        st.subheader("Scientific Error Analysis")

        if prediction is None:

            st.info("Train a model first.")

            return

        c1, c2, c3 = st.columns(3)

        with c1:

            st.metric(

                "Relative L2 Error",

                f"{ErrorDashboard.relative_l2(prediction):.6f}"

            )

            st.metric(

                "RMSE",

                f"{ErrorDashboard.rmse(prediction):.6f}"

            )

        with c2:

            st.metric(

                "MAE",

                f"{ErrorDashboard.mae(prediction):.6f}"

            )

            st.metric(

                "PDE Residual",

                f"{ErrorDashboard.pde_residual(prediction):.6f}"

            )

        with c3:

            st.metric(

                "Maximum Error",

                f"{ErrorDashboard.max_error(prediction):.6f}"

            )

            st.metric(

                "Mean Error",

                f"{ErrorDashboard.mean_error(prediction):.6f}"

            )

        st.divider()

        st.plotly_chart(

            ErrorDashboard.heatmap(

                prediction

            ),

            use_container_width=True,

            key="error_heatmap"

        )

        st.divider()

        st.plotly_chart(

            ErrorDashboard.histogram(

                prediction

            ),

            use_container_width=True,

            key="error_histogram"

        )

        st.divider()

        st.success("Scientific Error Analysis Completed")