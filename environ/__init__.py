# This file is part of the django-environ.
#
# Copyright (c) 2021, Serghei Iakovlev <egrep@protonmail.ch>
# Copyright (c) 2013-2021, Daniele Faraglia <daniele.faraglia@gmail.com>
#
# For the full copyright and license information, please view
# the LICENSE.txt file that was distributed with this source code.

"""
This module provides a Django-environ package.

django-environ allows you to utilize 12factor inspired environment variables to configure your Django application.

Misc variables:

    __copyright__
    __version__
    __license__
    __author__
    __author_email__
    __maintainer__
    __maintainer_email__
    __url__
    __description__

Refer to the `documentation <https://django-environ.readthedocs.org/>`_
for details on the use of this package.
"""

from .environ import *