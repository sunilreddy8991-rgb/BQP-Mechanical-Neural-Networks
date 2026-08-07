import plotly.graph_objects as go


class HeatMap:

    @staticmethod
    def create(z):

        fig = go.Figure(

            data=go.Heatmap(

                z=z,

                colorscale="Viridis"

            )

        )

        fig.update_layout(

            title="PDE Solution",

            xaxis_title="Time",

            yaxis_title="Position",

            height=600,

            template="plotly_white"

        )

        return fig