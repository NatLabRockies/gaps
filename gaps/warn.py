"""Custom Warning for GAPs"""

import logging

logger = logging.getLogger("gaps")


# ruff:ignore[non-camel-case-class-name]
class gapsWarning(UserWarning):
    """Generic gaps Warning"""

    def __init__(self, *args, **kwargs):
        """Init exception and broadcast message to logger"""
        super().__init__(*args, **kwargs)
        if args:
            logger.warning(str(args[0]), stacklevel=2)


# ruff:ignore[non-camel-case-class-name]
class gapsCollectionWarning(gapsWarning):
    """gaps Collection waring"""


# ruff:ignore[non-camel-case-class-name]
class gapsHPCWarning(gapsWarning):
    """gaps HPC warning"""


# ruff:ignore[non-camel-case-class-name]
class gapsDeprecationWarning(gapsWarning, DeprecationWarning):
    """gaps deprecation warning"""
