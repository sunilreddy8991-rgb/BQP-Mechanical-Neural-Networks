import streamlit as st
import plotly.graph_objects as go


class TrainingDashboard:

    @staticmethod
    def line_chart(title, y, color):

        fig = go.Figure()

        fig.add_trace(

            go.Scatter(

                y=y,

                mode="lines",

                line=dict(

                    color=color,

                    width=3

                )

            )

        )

        fig.update_layout(

            title=title,

            template="plotly_white",

            height=420,

            margin=dict(

                l=20,

                r=20,

                t=50,

                b=20

            )

        )

        return fig

    @staticmethod
    def render(results):

        c1, c2 = st.columns(2)

        with c1:

            st.plotly_chart(

                TrainingDashboard.line_chart(

                    "Total Loss",

                    results["loss_history"],

                    "#2563EB"

                ),

                use_container_width=True,

                key="total_loss"

            )

        with c2:

            st.plotly_chart(

                TrainingDashboard.line_chart(

                    "Physics Loss",

                    results["physics_loss"],

                    "#DC2626"

                ),

                use_container_width=True,

                key="physics_loss"

            )

        c3, c4 = st.columns(2)

        with c3:

            st.plotly_chart(

                TrainingDashboard.line_chart(

                    "Boundary Loss",

                    results["boundary_loss"],

                    "#059669"

                ),

                use_container_width=True,

                key="boundary_loss"

            )

        with c4:

            st.plotly_chart(

                TrainingDashboard.line_chart(

                    "Initial Condition Loss",

                    results["initial_loss"],

                    "#EA580C"

                ),

                use_container_width=True,

                key="initial_loss"

            )