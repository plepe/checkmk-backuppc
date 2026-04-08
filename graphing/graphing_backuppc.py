#!/usr/bin/env python3

from cmk.graphing.v1 import Title
from cmk.graphing.v1.graphs import Graph, MinimalRange
from cmk.graphing.v1.metrics import Color, DecimalNotation, Metric, Unit
from cmk.graphing.v1.perfometers import Closed, FocusRange, Open, Perfometer

metric_backuppc_ageBackup = Metric(
    name = "ageBackup",
    title = Title("Age of last successful backup"),
    unit = Unit(TimeNotation("s")),
    color = "15/a",
)

metric_backuppc_ageFullBackup = Metric(
    name = "ageFullBackup",
    title = Title("Age of last full backup"),
    unit = Unit(TimeNotation("s")),
    color = "15/a",
)

metric_backuppc_sizeFullBackup = Metric(
    name = "sizeFullBackup",
    title = Title("Size of last full backup"),
    unit = Unit(DecimalNotation("bytes")),
    color = "15/a",
)
