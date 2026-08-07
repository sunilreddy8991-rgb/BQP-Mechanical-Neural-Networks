import plotly.graph_objects as go


class ModelMetrics:

    @staticmethod
    def create(metrics):

        labels = list(metrics.keys())

        values = list(metrics.values())

        fig = go.Figure(

            go.Bar(

                x=labels,

                y=values

            )

        )

        fig.update_layout(

            title="Model Metrics",

            template="plotly_white",

            height=500

        )

        return fig