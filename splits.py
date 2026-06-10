"""Temporal train / eval / test splitting for BTCUSDT data."""

from __future__ import annotations

import pandas as pd

EVAL_START = pd.Timestamp("2026-03-01")
TEST_START = pd.Timestamp("2026-04-01")


def split_by_time(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """Split a time-sorted dataframe into train, eval, and test sets.

    - train: rows before 2026-03
    - eval:  2026-03
    - test:  2026-04 onward
    """
    df_train = df[df["open_time"] < EVAL_START].copy()
    df_eval = df[(df["open_time"] >= EVAL_START) & (df["open_time"] < TEST_START)].copy()
    df_test = df[df["open_time"] >= TEST_START].copy()
    return df_train, df_eval, df_test
