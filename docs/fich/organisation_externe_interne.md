# Comprendre l'organisation externe et interne des fichiers
> Trouvé sur reddit sinon j'aurais été dans la merde

*Guide général pour comprendre comment les fichiers sont identifiés, organisés et interprétés par les logiciels.*

## 1. Introduction

Un fichier informatique n'est pas simplement un nom accompagné d'une extension.

Derrière un fichier comme `photo.png`, `document.pdf` ou `archive.zip`, il existe une organisation précise de données binaires.

Pour comprendre comment fonctionne un fichier, il faut distinguer deux niveaux :

- **L'organisation externe** : les informations et indices qui permettent d'identifier le type de fichier.
- **L'organisation interne** : la manière dont les données sont structurées à l'intérieur du fichier.

Cette distinction est importante pour développer des logiciels capables de détecter, lire, analyser et transformer des fichiers.

---

## 2. L'organisation externe d'un fichier

L'organisation externe regroupe les informations qui permettent à un système ou à un programme de reconnaître un fichier.

### 2.1 Le nom et l'extension

Exemples :

```text
photo.png
document.pdf
archive.zip
```

L'extension est généralement la partie du nom située après le dernier point.

Elle donne une indication sur le format du fichier.

Cependant, elle ne garantit pas son contenu réel. Un fichier PDF peut être renommé en `photo.png` sans que ses données internes changent.

### 2.2 Le type MIME

Un type MIME est une étiquette normalisée qui décrit la nature d'un contenu.

Exemples :

| Format | Type MIME |
|---|---|
| PNG | `image/png` |
| JPEG | `image/jpeg` |
| PDF | `application/pdf` |
| ZIP | `application/zip` |
| JSON | `application/json` |
| MP3 | `audio/mpeg` |

Les types MIME sont utilisés par les navigateurs, les serveurs et les applications pour indiquer comment traiter un contenu.

Un type MIME peut être fourni par une application, déduit de l'extension ou détecté en examinant le fichier.

Il ne constitue pas à lui seul une preuve que le contenu est valide.

### 2.3 Les octets et les signatures

Un fichier est enregistré sous forme d'une suite d'octets (*bytes*).

Un octet est une valeur comprise entre 0 et 255.

Certains formats possèdent des séquences d'octets caractéristiques appelées :

- Signatures binaires ;
- Magic bytes ;
- Magic numbers.

Exemple : un fichier PNG commence par les octets suivants :

```text
89 50 4E 47 0D 0A 1A 0A
```

Un programme peut lire ces octets et les comparer à une signature connue.

Cela permet d'identifier une famille de formats même lorsque l'extension est absente ou incorrecte.

Attention : une signature ne garantit pas que le fichier entier est valide. Un fichier peut commencer par une signature PNG et être corrompu ou incomplet ensuite.

### 2.4 L'offset

L'offset représente la position à laquelle commencer la lecture dans un fichier.

Les positions commencent à zéro.

Exemple :

```text
Position :  0   1   2   3   4   5   6   7   8
Octet :    89  50  4E  47  0D  0A  1A  0A  ...
```

- Offset 0 : premier octet.
- Offset 1 : deuxième octet.
- Offset 8 : neuvième octet.

Certaines signatures peuvent se trouver ailleurs qu'au début du fichier.

L'offset permet donc de savoir précisément où chercher une séquence d'octets.

### 2.5 L'hexadécimal

L'hexadécimal est une représentation des nombres en base 16.

Il est très utilisé pour afficher et examiner les données binaires.

Exemple :

```text
89 50 4E 47
```

Peut également s'écrire :

```text
89504E47
```

Les deux écritures représentent les mêmes octets.

Dans un catalogue de formats, une propriété `hex` contient la séquence d'octets recherchée.

Elle est associée à un offset qui indique sa position dans le fichier.

### 2.6 Les métadonnées

Les métadonnées sont des informations supplémentaires qui décrivent un élément.

Dans un catalogue de formats, elles peuvent décrire les caractéristiques générales d'un format.

Exemple :

```json
{
    "lossless": true,
    "transparency": true,
    "animated": false
}
```

Ces propriétés indiquent respectivement :

- La possibilité d'une compression sans perte.
- La prise en charge de la transparence.
- La prise en charge de l'animation.

Il faut distinguer les métadonnées descriptives d'un format des métadonnées contenues dans un fichier particulier.

Par exemple, une photographie peut contenir des informations EXIF concernant l'appareil photo, la date de prise de vue ou les paramètres photographiques.

---

## 3. L'organisation interne d'un fichier

L'organisation interne décrit comment les données sont rangées dans le fichier.

Chaque format possède ses propres règles.

Selon le format, on peut retrouver :

- Des en-têtes (*headers*).
- Des sections.
- Des blocs (*chunks*).
- Des tables.
- Des index.
- Des données compressées.
- Des métadonnées.
- Des contrôles d'intégrité.

Pour comprendre un fichier, un logiciel doit connaître les règles définies par son format.

### 3.1 Les en-têtes (Headers)

Un en-tête contient généralement des informations nécessaires à l'interprétation du fichier.

Il peut notamment indiquer :

- La version du format.
- La taille de certaines données.
- Le nombre d'éléments.
- Le type de contenu.
- L'organisation des données.

Les en-têtes permettent au logiciel de savoir comment interpréter la suite du fichier.

### 3.2 Les blocs (Chunks)

Certains formats organisent leurs données en blocs indépendants.

Chaque bloc peut posséder :

- Un identifiant.
- Une longueur.
- Des données.
- Une somme de contrôle.

Cette organisation facilite la lecture et l'interprétation des différentes parties du fichier.

### 3.3 Les sections

D'autres formats utilisent des sections pour séparer leurs différentes informations.

Par exemple, un exécutable peut contenir :

- Une section de code.
- Une section de données.
- Des informations de liaison.
- Des ressources.

Chaque section possède un rôle particulier.

### 3.4 Les tables et les index

Certains formats utilisent des tables pour référencer les données.

Elles permettent de retrouver rapidement des éléments sans parcourir intégralement le fichier.

Les archives ZIP utilisent notamment un répertoire central qui référence les fichiers présents dans l'archive.

---

## 4. Exemples de structures internes

### 4.1 PNG : format d'image

Un fichier PNG commence par une signature de 8 octets :

```text
89 50 4E 47 0D 0A 1A 0A
```

Après cette signature, le fichier contient une succession de blocs appelés chunks.

Structure générale d'un chunk PNG :

```text
Longueur       (4 octets)
Type           (4 octets) 
Données        (variable) 
CRC            (4 octets) 
```

Principaux chunks :

| Chunk | Rôle |
|---|---|
| IHDR | Contient les dimensions et les caractéristiques essentielles de l'image. |
| PLTE | Contient une palette de couleurs lorsqu'elle est utilisée. |
| IDAT | Contient les données de l'image compressées. |
| IEND | Indique la fin du flux PNG. |

Un PNG peut également contenir des chunks supplémentaires comme `tEXt`, `iCCP` ou `eXIf`.

La signature permet d'identifier le format, tandis que les chunks permettent de comprendre le contenu de l'image.

### 4.2 ZIP : format d'archive

Une archive ZIP peut contenir plusieurs fichiers et dossiers.

Sa structure interne comprend notamment :

- Des enregistrements locaux décrivant les fichiers.
- Les données compressées ou non compressées.
- Un répertoire central.
- Un enregistrement de fin d'archive.

Le répertoire central permet de retrouver les éléments contenus dans l'archive.

Un logiciel peut donc reconnaître un ZIP sans nécessairement extraire son contenu.

Pour afficher les fichiers présents dans l'archive, il doit cependant interpréter sa structure interne.

### 4.3 PDF : format de document

Un fichier PDF contient différents objets qui représentent notamment :

- Du texte.
- Des images.
- Des polices.
- Des pages.
- Des annotations.
- Des ressources graphiques.

Il utilise des références entre objets et une table de références croisées ou une structure équivalente pour retrouver les éléments du document.

La structure interne permet au lecteur PDF de reconstruire les pages et leur contenu.

### 4.4 ELF : format d'exécutable

ELF est un format utilisé notamment sous Linux pour les exécutables et les bibliothèques partagées.

Sa structure contient notamment :

- Un en-tête ELF.
- Une table d'en-têtes de programme.
- Une table d'en-têtes de sections.
- Des sections contenant du code ou des données.

Cette organisation permet au système d'exploitation et aux outils d'analyse de comprendre comment charger ou examiner le programme.

---

## 5. Détection, validation et analyse

Ces trois opérations sont différentes.

### 5.1 Détection

La détection cherche à identifier le format probable d'un fichier.

Elle peut utiliser :

- L'extension.
- Le type MIME.
- Les signatures binaires.

Exemple :

```text
Fichier : image_inconnue

Résultat :
Format probable : PNG
```

### 5.2 Validation

La validation vérifie si le fichier respecte les règles de son format.

Elle peut contrôler :

- La cohérence des en-têtes.
- Les longueurs des blocs.
- Les positions des données.
- Les sommes de contrôle.
- La présence des éléments obligatoires.

Exemple :

```text
Format détecté : PNG
Validation : échec

Raison :
Chunk incomplet.
```

### 5.3 Analyse

L'analyse cherche à comprendre les informations contenues dans le fichier.

Exemple :

```text
Format : PNG
Largeur : 1920 pixels
Hauteur : 1080 pixels
Type de couleur : Truecolor
```

La détection identifie le format, la validation contrôle sa cohérence et l'analyse interprète son contenu.

---

## 7. Résumé

| Notion | Rôle |
|---|---|
| Extension | Indice visible dans le nom du fichier. |
| MIME type | Décrit la nature du contenu. |
| Signature | Séquence d'octets caractéristique d'un format. |
| Offset | Position à laquelle commencer une lecture. |
| Hex | Représentation hexadécimale des octets. |
| Metadata | Informations descriptives supplémentaires. |
| Header | En-tête contenant des informations structurelles. |
| Chunk | Bloc de données identifié dans certains formats. |
| Section | Partie d'un fichier ayant un rôle précis. |
| Table / Index | Structure permettant de référencer des données. |

### À retenir

**L'organisation externe aide à identifier le format d'un fichier.**

**L'organisation interne explique comment ses données sont structurées.**

**La détection identifie, la validation vérifie et l'analyse interprète.**