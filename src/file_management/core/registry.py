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

        # Les données brutes chargées depuis le fichier JSON
        self.__data: dict = dict()

        # Chargement du registre
        self._load()
        
    # Méthodes privées

    def _load(self) -> None:
        """
        Charge les données du registre depuis le fichier JSON.

        Raises:
            RegistryError: Si le fichier est introuvable, illisible
                        ou contient un JSON invalide.
        """

        # Vérifier l'existence du fichier
        if not self.__json_path.exists():
            raise RegistryError(f"Fichier du registre introuvable : {self.__json_path}")

        # Vérifier qu'il s'agit bien d'un fichier
        if not self.__json_path.is_file():
            raise RegistryError(f"Le chemin indiqué n'est pas un fichier : {self.__json_path}")

        # Charger les données JSON
        try:
            with self.__json_path.open("r", encoding="utf-8") as file:
                data = json.load(file)

        # from error => L'enchaînement explicite des exceptions (exception chaining).
        # Je déclenche cette nouvelle exception à cause de cette exception précédente. 
        # Python conserve alors les deux informations :
        except json.JSONDecodeError as error:
            raise RegistryError(f"Le fichier JSON est invalide : {error}") from error
        except (OSError, UnicodeDecodeError) as error:
            raise RegistryError(f"Impossible de lire le registre : {error}") from error

        # Vérifier le type de la racine JSON
        if not isinstance(data, dict):
            raise RegistryError("La racine du fichier JSON doit être un objet.")

        # Valider les données
        self._validate(data)

        # 6. Construire les index
        self.__data = data
        self._build_indexes()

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

    def get_data(self) -> dict:
       """
       Récupère les données brutes du registre.

       Returns:
           Les données chargées depuis le fichier JSON.
       """
       return self.__data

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