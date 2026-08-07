import plotly.graph_objects as go


class ComparisonChart:

    @staticmethod
    def create(

        labels,

        classical,

        quantum

    ):

        fig = go.Figure()

        fig.add_trace(

            go.Bar(

                name="PINN",

                x=labels,

                y=classical

            )

        )

        fig.add_trace(

            go.Bar(

                name="QAPINN",

                x=labels,

                y=quantum

            )

        )

        fig.update_layout(

            barmode="group",

            template="plotly_white",

            height=500,

            title="PINN vs QAPINN"

        )

        return fig