from analyzers.InsetChartAnalyzer import InsetChartAnalyzer
from analyzers.VectorStatsAnalyzer import VectorStatsAnalyzer
from analyzers.SummaryReportAnalyzer import SummaryReportAnalyzer
from idmtools.core.platform_factory import Platform
from idmtools.analysis.platform_anaylsis import PlatformAnalysis

if __name__ == "__main__":
    platform = Platform('CALCULON')

    experiments = {"5573a590-4bf3-ee11-aa12-b88303911bc1": "ITN with larv_trg_both",
                   "bed678d2-4cf3-ee11-aa12-b88303911bc1": "ITN with larv_trg_funestus",
                   "3b4deeec-4df3-ee11-aa12-b88303911bc1": "ITN with larv_trg_arabiensis"
                   }  #this part can be deleted as it was not in the original code

    for experiment_id, experiment_name in experiments.items(): #this part can be deleted as it was not in the original code

        platform_analysis = PlatformAnalysis(platform=platform, experiment_ids=[experiment_id],
                                             analyzers=[SummaryReportAnalyzer, InsetChartAnalyzer],
                                             analyzers_args=[],
                                             analysis_name=experiment_name,
                                             extra_args=dict(partial_analyze_ok=True)
                                             )
        analysis = platform_analysis

        analysis.analyze(check_status=True)
        wi = analysis.get_work_item()
        print(wi)
