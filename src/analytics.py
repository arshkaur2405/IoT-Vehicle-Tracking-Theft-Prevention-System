import pandas as pd


class FleetAnalytics:

    @staticmethod
    def total_vehicles(df):
        return df["vehicle_id"].nunique()

    @staticmethod
    def total_alerts(df):
        if "status" not in df.columns:
            return 0

        return len(
            df[df["status"].isin(
                ["WARNING", "THEFT ALERT"]
            )]
        )

    @staticmethod
    def average_speed(df):

        if len(df) == 0:
            return 0

        return round(
            df["speed"].mean(),
            2
        )

    @staticmethod
    def latest_status(df):

        if len(df) == 0:
            return "NO DATA"

        return df.iloc[-1]["status"]

    @staticmethod
    def vehicle_summary(df):

        return (
            df.groupby("vehicle_id")
            .agg({
                "speed": "mean",
                "risk_score": "max"
            })
            .reset_index()
        )
        # ..