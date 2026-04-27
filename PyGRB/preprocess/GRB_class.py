import os
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt
from astropy.io import fits
from astropy.stats import bayesian_blocks

from PyGRB.backend.admin import mkdir
from PyGRB.preprocess.grb import EmptyGRB
from PyGRB.fetch.get_BATSE import GetBATSEBurst


def make_GRB(**kwargs):
    pass


class BATSETTEList(object):
    """docstring for BATSETTEList."""

    def __init__(self, live_detectors = None):
        super(BATSETTEList, self).__init__()
        if self.verbose:
            print('Analysing BATSE TTE list data')

        fetch = GetBATSEBurst(trigger = self.trigger, datatype = self.datatype)
        with fits.open(fetch.path) as hdu_list:
            self._get_energy_bin_edges(hdu_list[1].data)
            count_data  = hdu_list[2].data

        self.detectors    = np.arange(8)
        self.det_count    = np.zeros( 8)
        self.photon_list  = []
        self.channel_list = []
        for i in range(8):
            det, num_phots, a1, a2, photons, channels = count_data[i]
            self.det_count[i] = num_phots
            self.photon_list.append(photons)
            self.channel_list.append(channels)

        if live_detectors is not None:
            self.live_detectors = live_detectors
        else:
            self.live_detectors = np.arange(8)
            print('Analysis running over all 8 detectors.')
            print('Would you rather analyse only the triggered detectors?')

        self.channel_1_times = self._sum_detectors(1)
        self.channel_2_times = self._sum_detectors(2)
        self.channel_3_times = self._sum_detectors(3)
        self.channel_4_times = self._sum_detectors(4)
        self.channels = [   self.channel_1_times, self.channel_2_times,
                            self.channel_3_times, self.channel_4_times]
        # channel x times are the photon arrival times in ANY channel.
        self.channel_x_times = self._sum_channels([1,2,3,4])
        self.sampling_rate = self._get_sampling_rate()
        if self.verbose:
            self._plot_arrival_histogram()

    def interpolate_data(self):
        pass

    def _get_energy_bin_edges(self, energy_data):
        ### 8 detectors x 4 bins => 5 edges
        pass

    def _get_triggered_detectors(self):
        """ get triggered detectors. """
        pass

    def _sum_detectors(self, j):
        ''' j indexes channel '''
        pass

    def _sum_channels(self, channels):
        pass

    def _get_sampling_rate(self, numbins = 100):
        pass

    def _interpolate_bins(self, channel = 'sum'):
        pass

    def _plot_arrival_histogram(self, channel = 'sum', numbins = 100):
        pass

    def bin_and_plot(self, channels = [0,1,2,3], binsize = 0.0050000027):
        pass
        # plt.show()


class BATSEGRB(BATSETTEList):
    """docstring for BATSEGRB."""

    def __init__(self, trigger, datatype, verbose = False, **kwargs):
        self.colours   = ['red', 'orange', 'green', 'blue']
        self.clabels   = ['1', '2', '3', '4']
        self.datatypes = {'discsc':'discsc', 'tte':'tte', 'tte_list' : 'tte_list'}
        try:
            self.trigger = int(trigger)
        except:
            raise ValueError(
                'Input variable `burst` should be an integer. '
                'Is {} when it should be int.'.format(type(burst)))
        try:
            self.datatype = self.datatypes[datatype]
        except:
            raise AssertionError(
                'Input variable `datatype` is {} when it '
                'should be `discsc` or `tte`.'.format(datatype))
        self.verbose   = verbose

        super(BATSEGRB, self).__init__(**kwargs)

        self.kwargs    = {  'colours'   : self.colours,
                            'clabels'   : self.clabels,
                            # 'labels'    : self.labels,
                            'datatype'  : self.datatype,
                            'burst'     : self.trigger,
                            'satellite' : 'BATSE'}

    def return_GRB(self):
        """ Creates a new GRB object with only bins and rates. """
        pass

if __name__ == '__main__':
    pass
