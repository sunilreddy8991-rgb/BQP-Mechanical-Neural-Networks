import streamlit as st
import plotly.graph_objects as go
import numpy as np
import pandas as pd


class ComparisonDashboard:

    @staticmethod
    def parameter_count(model):
        if model is None:
            return 0

        return sum(
            p.numel()
            for p in model.parameters()
            if p.requires_grad
        )

    @staticmethod
    def rmse(pred):
        if pred is None:
            return 0.0

        return float(
            np.sqrt(
                np.mean(pred ** 2)
            )
        )

    @staticmethod
    def mae(pred):
        if pred is None:
            return 0.0

        return float(
            np.mean(
                np.abs(pred)
            )
        )

    @staticmethod
    def render(
        classical_model,
        quantum_model,
        classical_results,
        quantum_results
    ):

        st.title("Benchmark Report")

        if classical_results is None or quantum_results is None:
            st.info("Train both Classical PINN and Quantum PINN first.")
            return

        classical_pred = st.session_state.get("classical_prediction")
        quantum_pred = st.session_state.get("prediction")

        c1, c2, c3, c4 = st.columns(4)

        with c1:
            st.metric(
                "PINN Loss",
                f"{classical_results['final_loss']:.6f}"
            )

        with c2:
            st.metric(
                "QAPINN Loss",
                f"{quantum_results['final_loss']:.6f}"
            )

        with c3:
            st.metric(
                "PINN Parameters",
                self.parameter_count(classical_model)
                if False else ComparisonDashboard.parameter_count(classical_model)
            )

        with c4:
            st.metric(
                "QAPINN Parameters",
                ComparisonDashboard.parameter_count(quantum_model)
            )

        st.divider()

        c1, c2, c3, c4 = st.columns(4)

        with c1:
            st.metric(
                "PINN RMSE",
                f"{ComparisonDashboard.rmse(classical_pred):.5f}"
            )

        with c2:
            st.metric(
                "QAPINN RMSE",
                f"{ComparisonDashboard.rmse(quantum_pred):.5f}"
            )

        with c3:
            st.metric(
                "PINN MAE",
                f"{ComparisonDashboard.mae(classical_pred):.5f}"
            )

        with c4:
            st.metric(
                "QAPINN MAE",
                f"{ComparisonDashboard.mae(quantum_pred):.5f}"
            )

        st.divider()

        labels = [
            "Loss",
            "Training Time",
            "Parameters"
        ]

        pinn = [
            classical_results["final_loss"],
            classical_results["training_time"],
            ComparisonDashboard.parameter_count(classical_model)
        ]

        qpinn = [
            quantum_results["final_loss"],
            quantum_results["training_time"],
            ComparisonDashboard.parameter_count(quantum_model)
        ]

        fig = go.Figure()

        fig.add_trace(
            go.Bar(
                name="PINN",
                x=labels,
                y=pinn
            )
        )

        fig.add_trace(
            go.Bar(
                name="QAPINN",
                x=labels,
                y=qpinn
            )
        )

        fig.update_layout(
            barmode="group",
            template="plotly_white",
            height=500
        )

        st.plotly_chart(
            fig,
            use_container_width=True,
            key="benchmark_chart"
        )

        st.divider()

        report = pd.DataFrame({
            "Metric": [
                "PINN Final Loss",
                "QAPINN Final Loss",
                "PINN Training Time",
                "QAPINN Training Time",
                "PINN Parameters",
                "QAPINN Parameters",
                "PINN RMSE",
                "QAPINN RMSE",
                "PINN MAE",
                "QAPINN MAE"
            ],
            "Value": [
                classical_results["final_loss"],
                quantum_results["final_loss"],
                classical_results["training_time"],
                quantum_results["training_time"],
                ComparisonDashboard.parameter_count(classical_model),
                ComparisonDashboard.parameter_count(quantum_model),
                ComparisonDashboard.rmse(classical_pred),
                ComparisonDashboard.rmse(quantum_pred),
                ComparisonDashboard.mae(classical_pred),
                ComparisonDashboard.mae(quantum_pred)
            ]
        })

        st.subheader("Benchmark Summary")

        st.dataframe(
            report,
            use_container_width=True,
            hide_index=True
        )

        csv = report.to_csv(index=False).encode("utf-8")

        st.download_button(
            "📥 Download Benchmark Report",
            csv,
            "benchmark_report.csv",
            "text/csv",
            use_container_width=True
        )