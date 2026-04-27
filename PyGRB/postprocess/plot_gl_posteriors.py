import numpy as np
import corner
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import scipy.stats as stats

import bilby

from PyGRB.postprocess.abp import AbstractBasePlot


class GravLens(AbstractBasePlot):
    """docstring for GravLens."""

    def __init__(self, **kwargs):
        self.plot_type = kwargs.get('p_type', 'presentation')
        HPC = kwargs.get('HPC')
        super(GravLens, self).__init__( plot_type = self.plot_type,
                                        residuals = None,
                                        nChannels  = 4,
                                        diagnostics = None,
                                        HPC = HPC)

        self.lens_bounds = kwargs.get('lens_bounds')
        self.fstring = kwargs.get('fstring')
        self.outdir  = kwargs.get('outdir')
        self.colours = ['red', 'orange', 'green', 'blue']
        self.clabels = ['1', '2', '3', '4']

        self.plot_delmu_delt()
        self.plot_mass_from_delmu_delt()

    def _generate_plot(self):
        pass



    def plot_delmu_delt(self):
        pass


    @staticmethod
    def _return_mass(time, mag):
        """ Returns the lens mass for a given time delay and magnification
            ratio. The returned value is M(1+z_l) if the lens is cosmological.

            See Narayan & Wallington (1992), or Krauss & Small (1991).
        """
        pass

    def open_result_file(self, fstring, outdir, clabel):
        pass


    def _draw_mass_kde(self, time, mag, colour, axes):
        """ Draws """
        pass

    def plot_mass_from_delmu_delt(self):
        pass


    def plot_vel_disp_from_delmu_delt(self):
        pass



if __name__ == '__main__':
    pass
