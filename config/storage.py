"""
Deprecated: Legacy storage module for WebP generation (no longer used).

This module remains only to avoid import errors in old environments. The
project now uses WhiteNoise's default CompressedStaticFilesStorage and does
not generate or reference .webp variants.
"""

raise ImportError(
    "config.storage is deprecated and unused. Remove any imports of this module."
)
