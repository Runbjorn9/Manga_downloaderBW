'''
Main file
'''

import os

from downloader import Downloader


def _split_env_list(value):
    '''Parse a comma-separated env var into a list, ignoring blanks.'''
    return [item.strip() for item in value.split(',') if item.strip()]


# Sensitive / per-user values are read from environment variables so they are
# never committed to source control. Set them before running, e.g.:
#   export MANGA_COOKIES="key1=value1; key2=value2"
#   export MANGA_URLS="https://.../url1,https://.../url2"
#   export MANGA_IMGDIRS="imgdir_for_url1,imgdir_for_url2"
# If unset, the placeholders below are used (the script will not download until
# you provide real values).
cookies = os.environ.get('MANGA_COOKIES', 'YOUR_COOKIES_HERE')
manga_url = _split_env_list(os.environ.get('MANGA_URLS', '')) or [
    'URL_1',
    'URL_2',
]
imgdir = _split_env_list(os.environ.get('MANGA_IMGDIRS', '')) or [
    'IMGDIR_FOR_URL_1',
    'IMGDIR_FOR_URL_2',
]

settings = {
    # Manga urls, should be the same website
    'manga_url': manga_url,
    # Your cookies
    'cookies': cookies,
    # Folder names to store the Manga, the same order with manga_url
    'imgdir': imgdir,
    # Resolution, (Width, Height), For coma this doesn't matter.
    'res': (784, 1200),
    # Sleep time for each page (Second), normally no need to change.
    'sleep_time': 1,
    # Time wait for page loading (Second), if your network is good, you can reduce this parameter.
    'loading_wait_time': 20,
    # Cut image, (left, upper, right, lower) in pixel, None means do not cut the image. This often used to cut the edge.
    # Like (0, 0, 0, 3) means cut 3 pixel from bottom of the image.
    # or set dynamic to allow the scrypt to cut_images dynamictly (This work only correct if start_page is None)
    # this removed whitespace on the corners, initialised by the Cover.
    'cut_image': None,
    # File name prefix, if you want your file name like 'klk_v1_001.jpg', write 'klk_v1' here.
    'file_name_prefix': '',
    # File name digits count, if you want your file name like '001.jpg', write 3 here.
    'number_of_digits': 3,
    # Start page, if you want to download from 3 page, set this to 3, None means from 0
    'start_page': None,
    # End page, if you want to download until 10 page, set this to 10, None means until finished
    'end_page': None,
}

if __name__ == '__main__':
    downloader = Downloader(**settings)
    downloader.download()
