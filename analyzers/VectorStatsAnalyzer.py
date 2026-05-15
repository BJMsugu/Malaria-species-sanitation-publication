import json
import os
import pandas as pd
import numpy as np
from typing import Dict, Any, Union
from idmtools.entities.ianalyzer import IAnalyzer as BaseAnalyzer

import matplotlib as mpl
from idmtools.entities.iworkflow_item import IWorkflowItem
from idmtools.entities.simulation import Simulation

from logging import getLogger

from idmtools.analysis.analyze_manager import AnalyzeManager
from idmtools.analysis.csv_analyzer import CSVAnalyzer
from idmtools.core import ItemType
from idmtools.core.platform_factory import Platform

mpl.use('Agg')


class VectorStatsAnalyzer(BaseAnalyzer):

    def __init__(self, title='idm', tags=None):
        super().__init__(filenames=["output\\ReportVectorStats.csv"])
        self.tags = ['Baseline', "Coverage", 'Retreatment_interval', 'Start_Day', 'Campaign duration', 'ITN_Start_Day',
                     'ITN_coverage', 'Run_Number', 'Larval_Capacity_funestus', 'Larval_Capacity_arabiensis']
        # self.channels = ['Population', 'Species', 'STATE_ADULT', 'STATE_INFECTIOUS']
        print(title)

    def initialize(self):
        """
        Initialize our Analyzer. At the moment, this just creates our output folder
        Returns:
        """
        if not os.path.exists(os.path.join(self.working_dir, "output")):
            os.mkdir(os.path.join(self.working_dir, "output"))

    def map(self, data: Dict[str, Any], item: Union[IWorkflowItem, Simulation]) -> Any:
        """
        Extracts the Statistical Population, Data channel from InsetChart.
        Called for Each WorkItem/Simulation.
        Args:
            data: Data mapping str to content of file
            item: Item to Extract Data from(Usually a Simulation)
        Returns:
        """
        df = data[self.filenames[0]]

        df = df[['Time', 'Species', 'Population', 'IndoorBitesCount-Infectious', 'OutdoorBitesCount-Infectious']]

        df = df[(df['Time'] > (365 * 3))]

        return df

    def reduce(self, all_data: Dict[Union[IWorkflowItem, Simulation], Any]) -> Any:
        """
        Create the Final Population JSON and Plot
        Args:
            all_data: Populate data from all the Simulations
        Returns:
            None
        """
        output_dir = os.path.join(self.working_dir, "output")

        df_final = pd.DataFrame()
        for s, v in all_data.items():
            dftemp = v.copy()
            for t in self.tags:
                dftemp[t] = [s.tags[t]] * len(v)
            dftemp.set_index(self.tags)
            df_final = pd.concat([df_final, dftemp])
            # df_final_arab = df_final[df_final["Species"] == "arabiensis"]
            # df_final_fun = df_final[df_final["Species"] == "funestus"]

        df_final.to_pickle('Vector stats.csv')

        groupby_tags = self.tags
        # groupby_tags.remove('Run_Number')

        df_final2 = df_final.groupby(groupby_tags + ['Time', 'Species'])['Population', 'IndoorBitesCount-Infectious',
                                                                         'OutdoorBitesCount-Infectious'].mean().reset_index()

        df_final2.to_csv(os.path.join(output_dir, "Vector stats_final.csv"))

        # groupby_tags = self.tags
        # groupby_tags.remove('Run_Number')
        #
        # df_allele_final = df_final.groupby(groupby_tags + ['Time'])[self.channels].apply(
        #     np.mean).reset_index()
        #
        # df_allele_final_std = df_final.groupby(groupby_tags + ['Time'])[self.channels].apply(np.std)
        # for c in self.channels:
        #     df_allele_final[c+'_std'] = list(df_allele_final_std[c])
        #
        # df_allele_final.to_csv(os.path.join(output_dir, "microsporidia_vector_stats_final.csv"))


if __name__ == '__main__':
    # Set the platform where you want to run your analysis
    # In this case we are running in BELEGOST since the Work Item we are analyzing was run on COMPS
    logger = getLogger()
    with Platform('CALCULON') as platform:
        # Initialize the analyser class with the path of the output csv file
        analyzers = [VectorStatsAnalyzer()]

        # Set the experiment id you want to analyze
        experiment_id = 'f36d11e6-8cdf-eb11-a9ec-b88303911bc1'

        # Specify the id Type, in this case an Experiment on COMPS
        manager = AnalyzeManager(partial_analyze_ok=True, ids=[(experiment_id, ItemType.EXPERIMENT)],
                                 analyzers=analyzers)
        manager.analyze()
