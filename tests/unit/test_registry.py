# coding: utf-8
"""
Tests du registre des formats de fichiers.
"""

# Modules
from pathlib import Path
from src.file_management.core.registry import FormatRegistry
from src.file_management.core.exceptions import RegistryError


# Constants
GREEN = "\033[92m"
RED = "\033[91m"
RESET = "\033[0m"


# Functions
def test_registry_file_not_found() -> None:
    """
    Vérifie le comportement avec un fichier JSON inexistant.
    """
    name: str = "fichier_inexistant.json"

    try:
        FormatRegistry(name)
        print(f"{GREEN}[PASS]{RESET} {name}")

    except RegistryError:
        print(f"{RED}[FAIL]{RESET} {name}")


def test_registry_file_exists() -> None:
    """
    Vérifie le chargement du fichier JSON existant.
    """
    name: str = "src/file_management/data/formats.json"
    json_path = Path(name)

    try:
        # Création du registre
        registry = FormatRegistry(json_path)

        # Vérification des données brutes du JSON
        data = registry.get_data()

        assert isinstance(data, dict), "Les données chargées ne sont pas un dictionnaire."
        assert "categories" in data, "La clé 'categories' est absente."

        print(f"{GREEN}[PASS]{RESET} {name}")
        print(f"\n--- DONNÉES DU REGISTRE ---\n{data}")

    except (RegistryError, AssertionError) as error:
        print(f"{RED}[FAIL]{RESET} {name} : {error}")


def test_registry_indexes() -> None:
    """
    Vérifie et affiche les index du Registry :
    formats, extensions et catégories.
    """

    name: str = "src/file_management/data/formats.json"

    try:
        # Création du registre
        registry = FormatRegistry(name)

        
        print(f"\n{GREEN}[PASS]{RESET} Index du Registry construits")

        # Afficher les formats
        print("\n--- FORMATS ---")

        for format_id, format_info in registry.get_all_formats().items():
            print(f"{format_id} : {format_info}")

        # Afficher les extensions
        print("\n--- EXTENSIONS ---")

        for extension, format_info in registry.get_all_extensions().items():
            print(f"{extension} -> {format_info.id}")

        # Afficher les catégories
        print("\n--- CATÉGORIES ---")

        for category, formats in registry.get_all_categories().items():
            print(f"\n{category.upper()} :")

            for format_info in formats:
                print(f"  - {format_info.id} : {format_info.name}")


    except RegistryError as error:
        print(f"{RED}[FAIL]{RESET} {name} : {error}")


def test_registry_filter() -> None:
    """
    Teste la recherche de formats par identifiant.
    """
    name: str = "src/file_management/data/formats.json"

    try:
        registry = FormatRegistry(name)

        print("\n--- TEST GET FORMAT ---")

        # Test 1 : Format existant
        name = "png"
        format_info = registry.get_format(name)
        print(f"Recherche : {name}")
        print(f"Résultat : {format_info}")

        # Test 2 : Format avec majuscules
        name = "PNG"
        format_info = registry.get_format(name)
        print(f"\nRecherche : {name}")
        print(f"Résultat : {format_info}")

        # Test 3 : Autre format existant
        name = "jpg"
        format_info = registry.get_format(name)
        print(f"\nRecherche : {name}")
        print(f"Résultat : {format_info}")

        # Test 4 : Format inexistant
        name = "machin"
        format_info = registry.get_format(name)
        print(f"\nRecherche : {name}")
        print(f"Résultat : {format_info}")

    except RegistryError as error:
        print(f"{RED}[FAIL]{RESET} Test de filtrage : {error}")

def test_registry_category() -> None:
    """
    Teste la recherche de catégories par identifiant.
    """
    name: str = "src/file_management/data/formats.json"

    try:
        registry = FormatRegistry(name)

        print("\n--- TEST GET CATEGORY ---")

        # Test 1 : Catégorie existante
        category = "images"
        formats = registry.get_category(category)
        print(f"Recherche : {category}")
        print(f"Résultat : {formats}")

        # Test 2 : Catégorie avec majuscules
        category = "IMAGES"
        formats = registry.get_category(category)
        print(f"\nRecherche : {category}")
        print(f"Résultat : {formats}")

        # Test 3 : Autre catégorie existante
        category = "documents"
        formats = registry.get_category(category)
        print(f"\nRecherche : {category}")
        print(f"Résultat : {formats}")

        # Test 4 : Catégorie inexistante
        category = "machin"
        formats = registry.get_category(category)
        print(f"\nRecherche : {category}")
        print(f"Résultat : {formats}")

    except RegistryError as error:
        print(f"{RED}[FAIL]{RESET} Test de recherche par catégorie : {error}")

# Main
if __name__ == "__main__":
    # python3 -m tests.unit.test_registry
    """
    It's the test_registry program.
    """

    print("\n--- TESTS DU FORMAT REGISTRY ---\n")

    # TEST 1 : Chargement des fichiers
    print("\n----- TEST N°1 : CHARGEMENT -----\n")

    test_registry_file_not_found()
    test_registry_file_exists()

    # TEST 2 : GET généraux
    print("\n----- TEST N°2 : GET GÉNÉRAUX -----\n")

    test_registry_indexes()

    # TEST 3 : Filtrage
    print("\n----- TEST N°3 : FILTRAGE -----\n")

    test_registry_filter()

    test_registry_category()