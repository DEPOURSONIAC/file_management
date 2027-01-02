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

        J'ai pas mal galéré à faire cette fonction, surtout pour comprendre
        comment vérifier toutes les données du fichier JSON.

        J'ai dû faire pas mal de recherches sur Google, regarder des tutos
        YouTube, demander de l'aide à l'IA et lire des discussions sur Reddit.

        Je pense que la fonction est maintenant opérationnelle. J'ai fait
        plusieurs tests pour vérifier son fonctionnement, mais je ne suis
        pas à l'abri d'avoir oublié quelque chose ou d'avoir fait une erreur
        quelque part. Elle pourra donc être améliorée par la suite.
        """

        # Vérifier la version du schéma
        if data.get("schema_version") != 1:
            raise RegistryError("Version du schéma invalide ou non supportée.")

        # Vérifier la version du catalogue
        if not isinstance(data.get("catalog_version"), str):
            raise RegistryError("La version du catalogue est invalide.")

        #  Vérifier les catégories
        categories = data.get("categories")

        if not isinstance(categories, dict) or not categories:
            raise RegistryError("Les catégories sont invalides.")

        #  Parcourir les catégories
        for category_id, category_data in categories.items():

            if not isinstance(category_data, dict):
                raise RegistryError(f"Catégorie invalide : {category_id}")

            if not isinstance(category_data.get("description"), str):
                raise RegistryError(f"Description invalide : {category_id}")

            formats = category_data.get("formats")

            if not isinstance(formats, dict) or not formats:
                raise RegistryError(f"Formats invalides : {category_id}")

            # Parcourir les formats
            for format_id, format_data in formats.items():

                if not isinstance(format_data, dict):
                    raise RegistryError(f"Format invalide : {format_id}")

                if not isinstance(format_data.get("name"), str):
                    raise RegistryError(f"Nom invalide : {format_id}")

                # Vérifier les extensions
                extensions = format_data.get("extensions")

                if not isinstance(extensions, list) or not extensions:
                    raise RegistryError(f"Extensions invalides : {format_id}")

                for extension in extensions:
                    if not isinstance(extension, str) or not extension.startswith("."):
                        raise RegistryError(f"Extension invalide : {format_id}")

                # Vérifier les MIME types

                mime_types = format_data.get("mime_types")
                if not isinstance(mime_types, list):
                    raise RegistryError(f"MIME types invalides : {format_id}")

                # Vérifier les signatures
                signatures = format_data.get("signatures")

                if not isinstance(signatures, list):
                    raise RegistryError(f"Signatures invalides : {format_id}")

                for signature in signatures:

                    if not isinstance(signature, dict):
                        raise RegistryError(f"Signature invalide : {format_id}")

                    if type(signature.get("offset")) is not int or signature["offset"] < 0:
                        raise RegistryError(f"Offset invalide : {format_id}")

                    hex_value = signature.get("hex")

                    if not isinstance(hex_value, str):
                        raise RegistryError(f"Signature hexadécimale invalide : {format_id}")

                    try:
                        bytes.fromhex(hex_value)
                    except ValueError as error:
                        raise RegistryError(f"Signature hexadécimale invalide : {format_id}") from error

                # Vérifier les métadonnées
                metadata = format_data.get("metadata", {})

                if not isinstance(metadata, dict):
                    raise RegistryError(f"Métadonnées invalides : {format_id}")


    def _build_indexes(self) -> None:
        """
        Construit les index permettant de rechercher rapidement les formats.
        """

        # Dictionnaires temporaires
        formats: dict[str, FormatInfo] = {}
        extensions: dict[str, FormatInfo] = {}
        categories: dict[str, list[FormatInfo]] = {}

        # Parcourir les catégories
        for category_id, category_data in self.__data["categories"].items():

            # Créer la liste des formats de cette catégorie
            categories[category_id] = []

            # Parcourir les formats de la catégorie
            for format_id, format_data in category_data["formats"].items():

                # Vérifier que l'identifiant du format n'existe pas déjà
                if format_id in formats:
                    raise RegistryError(f"Identifiant de format dupliqué : {format_id}")

                # Créer l'objet FormatInfo
                format_info = FormatInfo(id=format_id, name=format_data["name"], category=category_id, extensions=tuple(format_data["extensions"]), mime_types=tuple(format_data["mime_types"]), signatures=tuple(format_data["signatures"]), metadata=format_data.get("metadata", {}).copy())

                # Ajouter le format dans l'index principal
                formats[format_id] = format_info

                # Ajouter le format dans sa catégorie
                categories[category_id].append(format_info)

                # Indexer chaque extension
                for extension in format_info.extensions:

                    # Normaliser l'extension
                    extension = extension.lower()

                    # Vérifier les doublons d'extensions
                    if extension in extensions:
                        raise RegistryError(f"Extension déjà utilisée : {extension}")

                    # Associer l'extension au format
                    extensions[extension] = format_info

        # Remplacer les index de la classe par les index construits
        self.__formats = formats
        self.__extensions = extensions
        self.__categories = categories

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
        return self.__formats.get(format_id.lower())

    def get_format_by_extension(self, extension: str ) -> FormatInfo | None:
        """
        Recherche un format à partir de son extension.

        Args:
            extension: Extension du fichier (ex: ".png").

        Returns:
            Le format correspondant ou None s'il est introuvable.
        """
        pass

    def get_category(self, category: str) -> list[FormatInfo] | None:
        """
        Récupère tous les formats appartenant à une catégorie.

        Args:
            category: Identifiant de la catégorie recherchée (ex: "images").

        Returns:
            Une liste contenant les formats de la catégorie,
            ou None si la catégorie est introuvable.
        """
        return self.__categories.get(category.lower())

    def get_all_formats(self) -> dict[str, FormatInfo]:
        """
        Récupère l'ensemble des formats disponibles dans le registre.

        Returns:
            Un dict contenant tous les formats enregistrés.
        """
        return self.__formats

    def get_all_categories(self) -> dict[str, list[FormatInfo]]:
            """
            Récupère l'ensemble des categories disponibles dans le registre.
    
            Returns:
                Un tuple contenant tous les categories enregistrés.
            """
            return self.__categories

    def get_all_extensions(self) -> dict[str, FormatInfo]:
            """
            Récupère l'ensemble des extensions disponibles dans le registre.
    
            Returns:
                Un dict contenant tous les extensions enregistrés.
            """
            return self.__extensions