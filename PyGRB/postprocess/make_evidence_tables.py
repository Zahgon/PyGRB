import numpy as np
import pandas as pd
from abc import ABCMeta

import bilby
from prettytable import PrettyTable


from PyGRB.backend.makemodels import create_model_from_key

class EvidenceTables(object):
    """
    Defines the :class:`~EvidenceTables` class of the *PyGRB* package.
    This is an abstract class that contains the private methods of the
    :class:`~.PulseFitter` class. These methods predominantly translate fitting
    parameters into labels for file or folder names and vice versa.
    """

    def __init__(self):
        super(EvidenceTables, self).__init__()

    def get_evidence_from_models(self, model_dict, channels = None):
        """
        A method to generate the evidence tables for the given channels
        for the specified models. Returns one table per channel. Creates both
        .txt tables and .tex tables.

        Parameters
        ----------
        model_dict : Dict.
            A dictionary of models to be evaluated, and model evidence tabulated.
            Each model will be a dict {}.
        channels : list.
            A list of integers. The channels to be evaluated.
        """
        pass

    def _evidence_table_to_txt(self, models, channels, keys):
        """
        Returns the evidence tables as a single .txt file.
        See :meth:`~get_evidence_from_models`.
        """
        pass

    def _evidence_table_to_latex(self, models, channels, keys):
        """
        Returns the evidence tables as a separate .tex files for each channel.
        See :meth:`~get_evidence_from_models`.
        """
        pass
