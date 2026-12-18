"""Custom Exceptions and Errors for gaps"""

import logging

logger = logging.getLogger("gaps")


# ruff:ignore[non-camel-case-class-name]
class gapsError(Exception):
    """Generic gaps Error"""

    def __init__(self, *args, **kwargs):
        """Init exception and broadcast message to logger"""
        super().__init__(*args, **kwargs)
        if args:
            logger.error(str(args[0]), stacklevel=2)


# ruff:ignore[non-camel-case-class-name]
class gapsConfigError(gapsError):
    """gaps ConfigError"""


# ruff:ignore[non-camel-case-class-name]
class gapsExecutionError(gapsError):
    """gaps ExecutionError"""


# ruff:ignore[non-camel-case-class-name]
class gapsFileNotFoundError(gapsError, FileNotFoundError):
    """gaps FileNotFoundError"""


# ruff:ignore[non-camel-case-class-name]
class gapsIndexError(gapsError, IndexError):
    """gaps IndexError"""


# ruff:ignore[non-camel-case-class-name]
class gapsIOError(gapsError, IOError):
    """gaps IOError"""


# ruff:ignore[non-camel-case-class-name]
class gapsKeyError(gapsError, KeyError):
    """gaps KeyError"""


# ruff:ignore[non-camel-case-class-name]
class gapsRuntimeError(gapsError, RuntimeError):
    """gaps RuntimeError"""


# ruff:ignore[non-camel-case-class-name]
class gapsTypeError(gapsError, TypeError):
    """gaps TypeError"""


# ruff:ignore[non-camel-case-class-name]
class gapsValueError(gapsError, ValueError):
    """gaps ValueError"""


# ruff:ignore[non-camel-case-class-name]
class gapsHPCError(gapsError):
    """gaps HPCError"""
