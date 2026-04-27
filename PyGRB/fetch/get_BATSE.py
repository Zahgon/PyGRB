import os
import urllib
import numpy as np

from bs4 import BeautifulSoup
from os.path import join, exists

def mkdir(directory):
    if not os.path.exists(directory):
        os.makedirs(directory)
    else:
        pass

class GetBATSEBurst():
    """
    A class to download BATSE bursts.

    Parameters
    ----------
    trigger : integer
        The BATSE trigger number.
    datatype : string
        The datatype desired. ('tte', or 'discsc')

    """

    def __init__(self, trigger, datatype, detector = None):
        datatypes = {   'tte'       : 'tte_bfits',
                        'tte_list'  : 'tte_list',
                        'stte_list' : 'stte_list',
                        'discsc'    : 'discsc_bfits',
                        'herb'      : f'herb_bfits_{detector}',
                        'sherb'     : f'sherb_bfits_{detector}'
                    }
        try:
            self._datatype = datatypes[datatype]
        except:
            raise AssertionError(
                f'Input variable `datatype` is {datatype} when it '
                f'should be `discsc`, `tte`, `tte_list`, or `stte_list`.')

        self._base_string = 'https://heasarc.gsfc.nasa.gov/FTP/compton/data/batse/trigger/'
        self._trigger     = trigger
        self._root        = f'data/BATSE/{datatype}/'
        self._file_name   = f'{datatypes[datatype]}_{trigger}.fits.gz'
        self._url         = self._make_url()

        mkdir(self._root)
        self.download_file()

    def _make_url(self):
        """
        Takes the trigger number and find the correct subfolder on the NASA
        server. Triggers are separated into folders of 200.

        Returns
        -------
        url : string
            Returns the url to the desired trigger folder on the NASA server.

        """
        pass

    def download_file(self):
        """
        Concatenates the trigger folder url with the filename of the required
        datatype and requests the file from the NASA server.
        """
        pass

if __name__ == '__main__':
    pass
