# coding: utf-8

"""Exceptions personnalisées de file_management."""

# Class
class FileManagementError(Exception):
    """Exception de base pour toutes les erreurs file_management."""


class RegistryError(FileManagementError):
    """Erreur liée au chargement ou à la gestion du registre des formats."""


class FormatDetectionError(FileManagementError):
    """Erreur survenue pendant la détection du format d'un fichier."""


class UnsupportedFormatError(FileManagementError):
    """Format de fichier non pris en charge."""


class ConversionError(FileManagementError):
    """Erreur survenue pendant une conversion."""