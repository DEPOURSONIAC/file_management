# coding: utf-8

"""Gestion du registre central des formats de fichiers."""

# Modules
import json
from pathlib import Path # Manipule les chemins & fichiers

# Classes
from .models import FormatInfo
from .exceptions import RegistryError


# Class
class FormatRegistry:
    """Charge et gère le registre des formats."""

    def __init__(self, json_path: str | Path) -> None:
        """
        Initialise le registre des formats.

        Args:
            json_path: Chemin vers le fichier JSON contenant les formats.
        """

        self.__json_path: Path = Path(json_path)
        self.__formats: dict[str, FormatInfo] = dict() # La mère genre JPEG => self.__formats = {"jpeg": jpeg, "png": png}
        self.__extensions: dict[str, FormatInfo] = dict() # Les filles: jpeg et jpg appartiennent à JPEG => self.__extensions = {".jpg": jpeg, ".jpeg": jpeg, ".png": png}
        self.__categories: dict[str, list[FormatInfo]] = dict() # La grand mure: Image/ vidéo/ documents/ exécutables => self.__categories = {"images": [jpeg, png]}

    # Méthodes privées

    def _load(self) -> None:
        """
        Charge les données du registre depuis le fichier JSON.
        """
        pass

    def _validate(self, data: dict) -> None:
        """
        Vérifie la structure et la validité des données du registre.

        Args:
            data: Données chargées depuis le fichier JSON.
        """
        pass

    def _build_indexes(self) -> None:
        """
        Construit les index permettant de rechercher rapidement les formats.
        """
        pass

    # Méthodes publiques

    def get_format(self, format_id: str) -> FormatInfo | None:
        """
        Recherche un format à partir de son identifiant.

        Args:
            format_id: Identifiant du format recherché (ex: "png").

        Returns:
            Le format correspondant ou None s'il est introuvable.
        """
        pass

    def get_format_by_extension(self, extension: str ) -> FormatInfo | None:
        """
        Recherche un format à partir de son extension.

        Args:
            extension: Extension du fichier (ex: ".png").

        Returns:
            Le format correspondant ou None s'il est introuvable.
        """
        pass

    def get_category(self, category: str) -> tuple[FormatInfo, ...]:
        """
        Récupère tous les formats appartenant à une catégorie.

        Args:
            category: Nom de la catégorie recherchée (ex: "images").

        Returns:
            Un tuple contenant les formats de la catégorie.
        """
        pass

    def get_all_formats(self) -> tuple[FormatInfo, ...]:
        """
        Récupère l'ensemble des formats disponibles dans le registre.

        Returns:
            Un tuple contenant tous les formats enregistrés.
        """
        pass