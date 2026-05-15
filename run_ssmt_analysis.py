from analyzers.InsetChartAnalyzer import InsetChartAnalyzer
from analyzers.VectorStatsAnalyzer import VectorStatsAnalyzer
from analyzers.SummaryReportAnalyzer import SummaryReportAnalyzer
from analyzers.VectorGenomeAnalyzerFunestus import VectorGenomeAnalyzerFunestus
from analyzers.VectorGenomeAnalyzerArabiensis import VectorGenomeAnalyzerArabiensis

from analyzers.VectorAlleleFrequencyAnalyzer_Arabiensis import VectorAlleleFrequencyAnalyzer_Arabiensis
from analyzers.VectorAlleleFrequencyAnalyzer_Funestus import VectorAlleleFrequencyAnalyzer_Funestus

from idmtools.core.platform_factory import Platform
from idmtools.analysis.platform_anaylsis import PlatformAnalysis

experiments = {'ac277f3e-5fca-f011-aa28-9440c9be2c51': 'LSM_long_ITNs_ITN_Kill_diff_start'}  #this part can be deleted as it was not in the original code
for experiment_id, experiment_name in experiments.items(): #this part can be deleted as it was not in the original code

    if __name__ == "__main__":
        platform = Platform('CALCULON')

        platform_analysis = PlatformAnalysis(platform=platform, experiment_ids=[experiment_id],
                                             analyzers=[InsetChartAnalyzer, SummaryReportAnalyzer],
                                             analyzers_args=[],
                                             analysis_name=experiment_name,
                                             extra_args=dict(partial_analyze_ok=True))

        analysis = platform_analysis
        analysis.analyze(check_status=True)
        wi = analysis.get_work_item()
        print(wi)

