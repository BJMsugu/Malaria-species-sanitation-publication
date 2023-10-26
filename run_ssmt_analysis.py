from analyzers.InsetChartAnalyzer import InsetChartAnalyzer
from analyzers.VectorStatsAnalyzer import VectorStatsAnalyzer
from idmtools.core.platform_factory import Platform
from idmtools.analysis.platform_anaylsis import PlatformAnalysis

if __name__ == "__main__":
    platform = Platform('CALCULON')
    analysis = PlatformAnalysis(platform=platform, experiment_ids=["94cfb734-0e6c-ee11-aa0b-b88303911bc1"],
                                analyzers=[InsetChartAnalyzer], #VectorStatsAnalyzer],
                                analyzers_args=[],
                                analysis_name="larviciding dur150 both box 2 days",
                                extra_args=dict(partial_analyze_ok=True)
                                )

    analysis.analyze(check_status=True)
    wi = analysis.get_work_item()
    print(wi)
