import plotly.graph_objects as go


class LossPlot:

    @staticmethod
    def create(loss_history, title="Training Loss"):

        fig = go.Figure()

        fig.add_trace(

            go.Scatter(

                y=loss_history,

                mode="lines",

                name="Loss"

            )

        )

        fig.update_layout(

            title=title,

            xaxis_title="Epoch",

            yaxis_title="Loss",

            template="plotly_white",

            height=500

        )

        return fig