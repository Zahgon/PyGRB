import sys
import math
import numpy as np
import scipy.special as special
from scipy.signal import convolve

MIN_FLOAT = sys.float_info[3]
MAX_FLOAT = sys.float_info[0]
MAX_EXP   = np.log(MAX_FLOAT)


def gaussian_pulse(times, start, scale, sigma):
    r"""
    The amplitude-normalised equation for a fast-rise expontential-decay pulse.
    The rate is calculated at each input time and returned as an array.

    .. math::

        S(t|A,\Delta,\sigma) = A \exp \left[
        \frac{\left( t - \Delta \right)^2}{2\sigma^2}
        \right]


    Parameters
    ----------
    times : array_like
        The input time array.
    start : float
        The start time of the pulse.
    scale : float
        The amplitude of the pulse.
    sigma : float
        The width of the pulse.

    Returns
    -------
    rate : ndarray
         Output array containing the pulse.

    """
    pass


def FRED_pulse(times, start, scale, tau, xi):
    r"""
    The amplitude-normalised equation for a fast-rise expontential-decay pulse.
    The rate is calculated at each input time and returned as an array.

    .. math::

        S(t|A,\Delta,\tau,\xi) = A \exp \left[ - \xi \left(
        \frac{t - \Delta}{\tau} + \frac{\tau}{t-\Delta}  \right) -2  \right]


    Parameters
    ----------
    times : array_like
        The input time array.
    start : float
        The start time of the pulse.
    scale : float
        The amplitude of the pulse.
    tau : float
        The duration of the pulse.
    xi : float
        The asymmetry of the pulse.

    Returns
    -------
    rate : ndarray
         Output array containing the pulse.

    """
    pass


def FRED_pulse_unnorm(times, start, scale, tau, xi):
    r"""
    The amplitude-unnormalised equation for a fast-rise expontential-decay pulse.
    The rate is calculated at each input time and returned as an array.

    .. math::

        S(t|A,\Delta,\tau,\xi) = A \exp \left[ - \xi \left(
        \frac{t - \Delta}{\tau} + \frac{\tau}{t-\Delta}  \right)   \right]


    Parameters
    ----------
    times : array_like
        The input time array.
    start : float
        The start time of the pulse.
    scale : float
        The amplitude of the pulse.
    tau : float
        The duration of the pulse.
    xi : float
        The asymmetry of the pulse.

    Returns
    -------
    rate : ndarray
         Output array containing the pulse.

    """
    pass


def FREDx_pulse(times, start, scale, tau, xi, gamma, nu):
    r"""
    The amplitude-normalised equation for a fast-rise expontential-decay pulse.
    The rate is calculated at each input time and returned as an array.

    .. math::

        S(t|A,\Delta,\tau,\xi,\gamma,\nu) = A \exp{\left[
            -\xi^\gamma\left(\frac{t-\Delta}{\tau}\right)^\gamma
            -\xi^\nu\left(\frac{\tau}{t-\Delta}\right)^\nu
            +\xi^{\frac{2\gamma\nu}{\gamma + \nu}}\cdot \left(
            \left( \frac{\gamma}{\nu}\right)^{\frac{-\gamma}{\gamma + \nu}} +
            \left( \frac{\gamma}{\nu}\right)^{\frac{\nu}{\gamma + \nu}} \right) \right]}


    Parameters
    ----------
    times : array_like
        The input time array.
    start : float
        The start time of the pulse.
    scale : float
        The amplitude of the pulse.
    tau : float
        The duration of the pulse.
    xi : float
        The asymmetry of the pulse.
    gamma: float
        An extra exponent on the pulse.
    nu: float
        An extra exponent on the pulse.

    Returns
    -------
    rate : ndarray
         Output array containing the pulse.

    """
    pass


def FREDx_pulse_unnorm(times, start, scale, tau, xi, gamma, nu):
    r"""
    The amplitude-unnormalised equation for a fast-rise expontential-decay pulse.
    The rate is calculated at each input time and returned as an array.

    .. math::

        S(t|A,\Delta,\tau,\xi,\gamma,\nu) = A \exp \left[
        - \xi^\gamma \left(\frac{t - \Delta}{\tau}\right)^\gamma
        - \xi^\nu   \left(\frac{\tau}{t-\Delta}\right)^\nu
        \right]


    Parameters
    ----------
    times : array_like
        The input time array.
    start : float
        The start time of the pulse.
    scale : float
        The amplitude of the pulse.
    tau : float
        The duration of the pulse.
    xi : float
        The asymmetry of the pulse.
    gamma: float
        An extra exponent on the pulse.
    nu: float
        An extra exponent on the pulse.

    Returns
    -------
    rate : ndarray
         Output array containing the pulse.

    """
    pass


def sine_gaussian(times, res_begin, sg_A, sg_lambda, sg_omega, sg_phi):
    r"""
    The sine-gaussian residual function. This pulse is not amplitude-normalised.

    .. math::

        \text{res}(t)= A_\text{res} \exp \left[
        - \left(\frac{t-\Delta_\text{res}} {\lambda_\text{res}}\right)^2
        \right] \cos\left(\omega t + \varphi \right)


    Parameters
    ----------
    times : array_like
        The input time array.
    res_begin : float
        The start time of the pulse.
    sg_A : float
        The amplitude of the pulse.
    sg_lambda : float
        The duration of the pulse.
    sg_omega : float
        The angular frequency of the cosine function.
    sg_phi: float
        The phase of the cosine function.

    Returns
    -------
    rate : ndarray
         Output array containing the residual.

    """
    pass


def modified_bessel(times, bes_A, bes_Omega, bes_s, res_begin, bes_Delta):
    """ Not Tested. """
    pass


def exp_decay(times, tau, start):
    pass

def convolution_gaussian(times, start, scale, sigma, tau):
    r"""
    Gaussian convolution function.

    .. math::

        S(t|A,\Delta,\sigma,\tau) = A \int_{-\infty}^{\infty} \exp \left[
        \frac{\left( z - \Delta \right)^2}{2\sigma^2}
        \right] \exp \left[ \frac{t - z + \Delta }{\tau} \right] dz

    Parameters
    ----------
    times : array_like
        The input time array.
    start : float
        The start time of the pulse.
    scale : float
        The amplitude of the pulse.
    sigma : float
        The duration of the pulse.
    tau : float
        The characteristic expontential decay scale.

    Returns
    -------
    rate : ndarray
         Output array containing the convolution.

    """
    pass



if __name__ == '__main__':
    pass
