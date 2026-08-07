import plotly.graph_objects as go


class TrainingPoints:

    @staticmethod
    def create(points):

        fig = go.Figure()

        fig.add_trace(

            go.Scatter(

                x=points["x_f"].detach().numpy().flatten(),

                y=points["t_f"].detach().numpy().flatten(),

                mode="markers",

                marker=dict(

                    size=3

                ),

                name="Physics"

            )

        )

        fig.add_trace(

            go.Scatter(

                x=points["x_ic"].detach().numpy().flatten(),

                y=points["t_ic"].detach().numpy().flatten(),

                mode="markers",

                marker=dict(

                    size=6

                ),

                name="Initial"

            )

        )

        fig.add_trace(

            go.Scatter(

                x=points["x_left"].detach().numpy().flatten(),

                y=points["t_bc"].detach().numpy().flatten(),

                mode="markers",

                marker=dict(

                    size=6

                ),

                name="Left BC"

            )

        )

        fig.add_trace(

            go.Scatter(

                x=points["x_right"].detach().numpy().flatten(),

                y=points["t_bc"].detach().numpy().flatten(),

                mode="markers",

                marker=dict(

                    size=6

                ),

                name="Right BC"

            )

        )

        fig.update_layout(

            title="Training Points",

            xaxis_title="x",

            yaxis_title="t",

            template="plotly_white",

            height=600

        )

        return fig