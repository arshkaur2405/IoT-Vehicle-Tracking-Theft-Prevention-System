import pandas as pd
import os


def append_record(file_path, record):

    new_df = pd.DataFrame([record])

    # File does not exist
    if not os.path.exists(file_path):
        new_df.to_csv(file_path, index=False)
        return

    # File exists but is empty
    if os.path.getsize(file_path) == 0:
        new_df.to_csv(file_path, index=False)
        return

    try:

        old_df = pd.read_csv(file_path)

        updated_df = pd.concat(
            [old_df, new_df],
            ignore_index=True
        )

        updated_df.to_csv(
            file_path,
            index=False
        )

    except Exception:

        new_df.to_csv(
            file_path,
            index=False
        )
        # ..