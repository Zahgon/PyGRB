import numpy as np
from scipy.special import gammaln

from bilby import Likelihood as bilbyLikelihood

from PyGRB.backend.makekeys import MakeKeys
from PyGRB.backend.rate_functions import *


class PoissonRate(MakeKeys, bilbyLikelihood):
    """
    Custom Poisson rate class inheriting from bilby.Likelihood.

    Parameters
    ----------
    x : array_like
        The array of times to be evaluated at.
    y : array of int
        The array of counts at each time step.
    channel : list of int
        The channels to be evaluated. Needed for the parameter keywords.
    lens : bool
        Should the rate be duplicated simulating a gravitational lensing event?

    """
    def __init__(self, x, y, channel, lens, **kwargs):
        super(PoissonRate, self).__init__(  lens = lens, channel = channel,
                                            **kwargs)
        self.x = x
        self.y = y
        self.parameters = {k: None for k in self.keys} ## creates a dict
        self.rate_lists = [gaussian_pulse, FRED_pulse, FREDx_pulse,
                           convolution_gaussian, sine_gaussian, modified_bessel]

    @staticmethod
    def calculate_rate(x, parameters, pulse_arr, key_list, rate_function, k):
        """
        Calculates the rate given pulse shape parameters and input times.

        Parameters
        ----------
        x : array_like
            The array of times to be evaluated at.
        parameters : dict
            dictionary of parameters from the sampler to be passed into the rate
            function.
        pulse_arr : list of int
            the array (list) of pulse keys (eg. [1, 3, 5]). These are then
            appended to the keys in key_list.
        key_list : list of str
            the list of generic keys appropriate for the rate function.
        rate_function : func
            the pulse / residual function through which all the parameters are
            passed.

        Returns
        -------
        array
            The rate calculated for each x.

        """
        pass

    @staticmethod
    def calculate_rate_lens(x, parameters, pulse_arr, key_list, rate_function, k):
        pass

    def _sum_rates(self, x, parameters, return_rate):
        pass


    def log_likelihood(self):
        pass

    def return_line_from_sample(self, sample_dict):
        pass

if __name__ == '__main__':
    pass
