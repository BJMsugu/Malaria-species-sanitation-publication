from analyzers.InsetChartAnalyzer import InsetChartAnalyzer
from analyzers import InsetChartAnalyzer, SummaryReportAnalyzer
from analyzers.VectorStatsAnalyzer import VectorStatsAnalyzer
from idmtools.core.platform_factory import Platform
from idmtools.analysis.platform_anaylsis import PlatformAnalysis

if __name__ == "__main__":
    platform = Platform('CALCULON')
    analysis = PlatformAnalysis(platform=platform, experiment_ids=["f6d3abbe-8da5-ee11-9eff-b88303912b51"],
                                analyzers=[SummaryReportAnalyzer, InsetChartAnalyzer], #VectorStatsAnalyzer],
                                analyzers_args=[],
                                analysis_name="larviciding",
                                extra_args=dict(partial_analyze_ok=True)
                                )

    analysis.analyze(check_status=True)
    wi = analysis.get_work_item()
    print(wi)
