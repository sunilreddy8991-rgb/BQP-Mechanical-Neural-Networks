import streamlit as st
import torch
import numpy as np
import plotly.graph_objects as go


class PDEDashboard:

    @staticmethod
    def predict(model):

        model.eval()

        x = torch.linspace(-1, 1, 100).reshape(-1, 1)
        t = torch.linspace(0, 1, 100).reshape(-1, 1)

        X, T = torch.meshgrid(
            x.squeeze(),
            t.squeeze(),
            indexing="ij"
        )

        xx = X.reshape(-1, 1)
        tt = T.reshape(-1, 1)

        with torch.no_grad():

            pred = model(
                xx,
                tt
            )

        pred = pred.reshape(
            100,
            100
        ).cpu().numpy()

        return X.numpy(), T.numpy(), pred

    @staticmethod
    def analytical_solution(X, T):

        return (

            -np.sin(

                np.pi * X

            )

            *

            np.exp(

                -T

            )

        )

    @staticmethod
    def surface(title, X, T, Z):

        fig = go.Figure(

            data=[

                go.Surface(

                    x=X,

                    y=T,

                    z=Z,

                    colorscale="Turbo"

                )

            ]

        )

        fig.update_layout(

            title=title,

            scene=dict(

                xaxis_title="x",

                yaxis_title="t",

                zaxis_title="u(x,t)"

            ),

            template="plotly_white",

            height=600

        )

        return fig

    @staticmethod
    def render(model):

        if model is None:

            st.warning(

                "Train model first."

            )

            return

        X, T, prediction = PDEDashboard.predict(model)

        truth = PDEDashboard.analytical_solution(

            X,

            T

        )

        error = np.abs(

            truth -

            prediction

        )

        if model.__class__.__name__ == "PINN":

            st.session_state.classical_prediction = prediction

        else:

            st.session_state.prediction = prediction

        st.subheader(

            "Figure 2 : Burgers Equation Comparison"

        )

        c1, c2 = st.columns(2)

        with c1:

            st.plotly_chart(

                PDEDashboard.surface(

                    "Ground Truth",

                    X,

                    T,

                    truth

                ),

                use_container_width=True,

                key="truth"

            )

        with c2:

            st.plotly_chart(

                PDEDashboard.surface(

                    "Model Prediction",

                    X,

                    T,

                    prediction

                ),

                use_container_width=True,

                key="prediction"

            )

        st.divider()

        st.plotly_chart(

            PDEDashboard.surface(

                "Prediction Error",

                X,

                T,

                error

            ),

            use_container_width=True,

            key="error_surface"

        )

        c1, c2, c3 = st.columns(3)

        with c1:

            st.metric(

                "RMSE",

                f"{np.sqrt(np.mean(error**2)):.6f}"

            )

        with c2:

            st.metric(

                "MAE",

                f"{np.mean(error):.6f}"

            )

        with c3:

            st.metric(

                "Relative L2",

                f"{np.linalg.norm(error)/(np.linalg.norm(truth)+1e-8):.6f}"

            )