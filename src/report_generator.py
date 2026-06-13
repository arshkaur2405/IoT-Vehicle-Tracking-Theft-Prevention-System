import os
import pandas as pd

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from reportlab.lib.styles import getSampleStyleSheet


class ReportGenerator:

    def generate_pdf(
        self,
        csv_file,
        output_file
    ):

        if not os.path.exists(csv_file):
            return

        df = pd.read_csv(csv_file)

        doc = SimpleDocTemplate(output_file)

        styles = getSampleStyleSheet()

        content = []

        title = Paragraph(
            "Vehicle Tracking Report",
            styles["Title"]
        )

        content.append(title)

        content.append(
            Spacer(1, 20)
        )

        content.append(
            Paragraph(
                f"Total Records: {len(df)}",
                styles["BodyText"]
            )
        )

        content.append(
            Paragraph(
                f"Vehicles: {df['vehicle_id'].nunique()}",
                styles["BodyText"]
            )
        )

        content.append(
            Spacer(1, 20)
        )

        last_rows = df.tail(20)

        for _, row in last_rows.iterrows():

            text = (
                f"{row['timestamp']} | "
                f"{row['vehicle_id']} | "
                f"{row['status']}"
            )

            content.append(
                Paragraph(
                    text,
                    styles["BodyText"]
                )
            )

        doc.build(content)
        # ..