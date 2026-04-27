import numpy as np
import scipy.stats as stats
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec

from PyGRB.postprocess.abp import AbstractBasePlot


def autocorrelations(x):
    """ Do a test to see if they are Gaussian distributed? """
    pass


class PlotPulseFit(AbstractBasePlot):
    """docstring for PlotPulseFit."""

    def __init__(self, *args, **kwargs):
        plot_type = kwargs.get('p_type', 'presentation')
        residuals = kwargs.get('residuals')
        channels  = kwargs.get('channels')
        datatype  = kwargs.get('datatype')
        diagnostics = kwargs.get('diagnostics')
        HPC = kwargs.get('HPC')

        super(PlotPulseFit, self).__init__( plot_type = plot_type,
                                            nChannels = len(channels),
                                            residuals = residuals,
                                            diagnostics = diagnostics,
                                            HPC = HPC)

        if datatype != 'tte_list':
            if len(channels) > 1:
                self.plot_multi_channel(*args, **kwargs)
            else:
                self.plot_single_channel(*args, **kwargs)
        else:
            if len(channels) > 1:
                self.plot_multi_channel_tte(*args, **kwargs)
            else:
                self.plot_single_channel_tte(*args, **kwargs)

    def plot_single_channel(self, x, y, y_err, y_cols, y_fit, channels,**kwargs):
        pass



    def plot_multi_channel(self,    x, y, y_err, y_cols, y_offsets, y_fit,
                                    channels, **kwargs):
        pass

    @staticmethod
    def plot_single_channel_tte(x, y, y_cols, y_fit, channels,**strings):
        pass

    @staticmethod
    def plot_multi_channel_tte(x, y, y_err, y_cols, y_offsets, y_fit, channels, **strings):
        pass

    @staticmethod
    def _make_PP_plot(axes, difference):
        pass

    @staticmethod
    def _make_correlogram(axes, x, difference):
        pass

if __name__ == '__main__':
    pass
