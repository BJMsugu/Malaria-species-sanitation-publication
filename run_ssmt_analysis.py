from analyzers.InsetChartAnalyzer import InsetChartAnalyzer
from analyzers.VectorStatsAnalyzer import VectorStatsAnalyzer
from idmtools.core.platform_factory import Platform
from idmtools.analysis.platform_anaylsis import PlatformAnalysis

if __name__ == "__main__":
    # platform = Platform('CALCULON')
    platform = Platform('BELEGOST')
    analysis = PlatformAnalysis(platform=platform, experiment_ids=["00ca1b2b-ba5f-ed11-a9ff-b88303911bc1"],
                                analyzers=[InsetChartAnalyzer], #VectorStatsAnalyzer],
                                analyzers_args=[],
                                analysis_name="Larvicide test",
                                extra_args=dict(partial_analyze_ok=True)
                                )

    analysis.analyze(check_status=True)
    wi = analysis.get_work_item()
    print(wi)