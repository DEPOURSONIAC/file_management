# coding: utf-8

"""Exceptions personnalisées de FileCore."""

# Class
class FileCoreError(Exception):
    """Exception de base pour toutes les erreurs FileCore."""


class RegistryError(FileCoreError):
    """Erreur liée au chargement ou à la gestion du registre des formats."""


class FormatDetectionError(FileCoreError):
    """Erreur survenue pendant la détection du format d'un fichier."""


class UnsupportedFormatError(FileCoreError):
    """Format de fichier non pris en charge."""


class ConversionError(FileCoreError):
    """Erreur survenue pendant une conversion."""