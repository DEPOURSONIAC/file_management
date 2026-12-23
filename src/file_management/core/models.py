# coding: utf-8

"""Modèles de données utilisés par le coeur de file_management."""

# Modules
from dataclasses import dataclass, field

# Class
@dataclass(frozen=True, slots=True)# frozen = empêcher de modifier les attributs; slots = créer des emplacements prédéfinis

class FormatInfo:
    """Décrit un format de fichier connu par file_management."""

    id: str # "png"
    name: str # "Portable Network Graphics"
    category: str # "images"
    extensions: tuple[str, ...] # 	(".png",)

    # On crée l'objet par défaut sans lui donner de valeur

    mime_types: tuple[str, ...] = () # Quel type de contenu contient un fichier. 
    # Déclaration du format (signature pas fiable d'un certains sens) -> "image/png" 
    # => mais ne garantit pas que le fichier corresponde réellement à ce format.

    signatures: tuple[dict, ...] = () # Stocke les signatures du fichier
    metadata: dict = field(default_factory=dict) # Données supplémentaires propres au format.
    # Nv dict crée à chaque instance (jsp pourquoi on fait pas juste metadata: dict = dict() 
    # Mais d'après l'IA et Reddit c'est mieux pour l'allocation mémoire et niveau sécurité)
    # Tant que ça fonctionne mdr