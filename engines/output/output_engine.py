from __future__ import annotations

from engines.output.report_builder import ReportBuilder
from engines.output.result_formatter import ResultFormatter


class OutputEngine:

    def __init__(self):

        self.report_builder = ReportBuilder()
        self.result_formatter = ResultFormatter()

    def generate(
        self,
        analysis: dict,
    ) -> dict:

        report = self.report_builder.build(analysis)

        return self.result_formatter.format(report)
