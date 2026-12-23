# FileForge

> **Universal File Converter — Convert, download, transform, and manage files locally.**

## 1. Project Overview

### Purpose

FileForge is a Linux application designed to convert, download, transform, and manage different types of files from a single application.

The software provides two complementary interfaces:

- **CLI**: Command-line interface for terminal usage, commands, and automation.
- **GUI**: Graphical user interface for performing the same operations visually.

Both interfaces share a common central processing engine.

The main goal is to provide a versatile and reliable tool that eliminates the need to rely on third-party websites, especially untrusted services, when converting potentially confidential files.

### Core Principles

- Local file processing.
- Privacy and security.
- Ease of use.
- Modular and extensible architecture.
- Compatibility between CLI and GUI.
- Robust error handling.
- Preservation of original files.

---

## 2. Technical Environment

| Component | Technology |
|---|---|
| Operating System | Linux |
| Main Language | Python |
| CLI | Typer |
| Graphical Interface | CustomTkinter |
| Testing | pytest |
| Dependency Management | pyproject.toml |
| Multimedia Conversion | FFmpeg |
| Multimedia Analysis | FFprobe |
| Multimedia Downloading | yt-dlp |
| Images | Pillow |
| PDF | pypdf |
| Office Documents | LibreOffice |
| Spreadsheets | openpyxl |
| Data Formats | json, PyYAML, lxml |

External dependencies must be checked during installation, and their availability must be clearly communicated to the user.

---

## 3. General Architecture

FileForge will use a modular architecture.

```text
                    FILEFORGE
                        |
             +----------+----------+
             |                     |
           (CLI)                 (GUI)
             |                     |
             +----------+----------+
                        |
                    CORE ENGINE
                        |
        +---------------+---------------+
        |               |               |
    CONVERTERS      DOWNLOADER       SERVICES
        |               |               |
    +---+---+        yt-dlp          History
    |   |   |        FFmpeg          Jobs
  Image PDF Audio                   File Detector
       Video
      Data
    Archive
        |
   LOCAL FILESYSTEM
```

### Directory Structure

```text
FileForge/
├── src/
│   └── fileforge/
│       ├── core/
│       │   ├── engine.py
│       │   ├── registry.py
│       │   ├── file_detector.py
│       │   ├── exceptions.py
│       │   └── models.py
│       │
│       ├── converters/
│       │   ├── images.py
│       │   ├── documents.py
│       │   ├── spreadsheets.py
│       │   ├── data.py
│       │   ├── audio.py
│       │   ├── video.py
│       │   └── archives.py
│       │
│       ├── downloader/
│       │   ├── downloader.py
│       │   ├── metadata.py
│       │   └── providers.py
│       │
│       ├── services/
│       │   ├── history.py
│       │   ├── jobs.py
│       │   └── file_manager.py
│       │
│       ├── cli/
│       │   ├── app.py
│       │   └── commands/
│       │
│       └── gui/
│           ├── app.py
│           ├── windows/
│           ├── widgets/
│           └── workers/
│
├── tests/
│   ├── unit/
│   ├── integration/
│   └── fixtures/
│
├── docs/
├── pyproject.toml
├── README.md
└── LICENSE
```

---

## 4. Conversion Features

### 4.1. Images

Supported formats:

- PNG
- JPG / JPEG
- WEBP
- BMP
- GIF (static images and appropriate animation handling)
- SVG (rendering into raster formats)

Features:

- Format conversion.
- Image resizing.
- Compression.
- Quality adjustment.
- Transparency preservation when supported by the target format.

### 4.2. Documents

Supported formats:

- PDF
- DOCX
- TXT
- ODT

Conversions:

- DOCX → PDF.
- PDF → Images.
- Images → PDF.
- TXT → PDF.
- DOCX → TXT.
- ODT → PDF.

PDF operations:

- Merge multiple PDF files.
- Split a PDF document.
- Extract pages.
- Rotate pages.
- Extract metadata.

Complex conversions requiring layout reconstruction cannot guarantee perfect formatting fidelity.

### 4.3. Spreadsheets

Supported formats:

- CSV
- XLSX
- ODS

Conversions:

- CSV → XLSX.
- XLSX → CSV.
- ODS → XLSX.
- XLSX → ODS.

### 4.4. Structured Data

Supported formats:

- JSON
- YAML
- XML
- CSV

Conversions:

- JSON ↔ YAML.
- JSON ↔ XML.
- CSV ↔ JSON.
- CSV → YAML.

Features:

- Syntax validation.
- Formatting and indentation.
- Error detection.
- Result preview.

### 4.5. Audio

Supported formats:

- MP3
- WAV
- FLAC
- OGG
- M4A

Conversions:

- WAV → MP3.
- MP3 → WAV.
- FLAC → MP3.
- OGG → MP3.
- M4A → MP3.

Features:

- Audio bitrate selection.
- Sample rate adjustment.
- Audio extraction from video files.
- Metadata preservation whenever possible.

### 4.6. Video

Supported formats:

- MP4
- MKV
- WEBM
- MOV
- AVI

Conversions:

- MP4 → MKV.
- MP4 → WEBM.
- MOV → MP4.
- AVI → MP4.

Features:

- Resolution selection.
- Codec selection.
- Video bitrate selection.
- Audio extraction.
- Display of technical information.
- Conversion without re-encoding whenever codecs are compatible.

### 4.7. Archives

Supported formats:

- ZIP
- TAR
- TAR.GZ
- 7Z
- RAR (extraction depending on available tools)

Features:

- Archive creation.
- Archive extraction.
- Container conversion whenever possible.
- Selective extraction.
- Error handling and corrupted archive detection.

---

## 5. URL-Based Downloading

FileForge will include a dedicated module for downloading multimedia content.

### Technologies

- yt-dlp.
- FFmpeg.
- FFprobe.

### Features

- Download videos from supported URLs.
- Download audio only when available.
- Select video quality.
- Select audio format.
- Display available metadata.
- Display download progress.
- Choose the destination directory.
- Automatically convert the downloaded file.

### Supported Output Formats

- Video: MP4, MKV, WEBM.
- Audio: MP3, WAV, FLAC, OGG.

### Usage Examples

```bash
# Download a video
fileforge download "URL"

# Download audio only
fileforge download "URL" --audio

# Download and convert to MP3
fileforge download "URL" --audio --to mp3

# Select video quality
fileforge download "URL" --quality 1080p
```

Downloading must comply with copyright laws, platform terms of service, and access restrictions. No access-control or protection bypassing mechanisms will be implemented.

---

## 6. Command-Line Interface (CLI)

The CLI must allow users to perform all major operations without using the graphical interface.

### Planned Commands

```bash
# Display help
fileforge --help

# Convert a file
fileforge convert image.png --to webp

# Convert a document
fileforge convert document.docx --to pdf

# Batch conversion
fileforge batch ./images --to webp

# Download multimedia content
fileforge download "URL"

# Display file information
fileforge info video.mp4

# Display conversion history
fileforge history

# Launch the graphical interface
fileforge gui
```

### CLI Requirements

- Clear and understandable error messages.
- Consistent exit codes.
- Progress bars.
- Output options.
- Support for file paths containing spaces.
- Ability to automate commands through scripts.

---

## 7. Graphical User Interface (GUI)

The GUI must provide the same features as the CLI.

### Main Screens

1. Home page and dashboard.
2. File conversion.
3. URL-based downloading.
4. History.
5. Settings.
6. File information.

### Features

- Drag and drop.
- File selection.
- Format selection.
- Destination directory selection.
- Batch conversion.
- Real-time progress updates.
- Operation cancellation.
- Error display.
- Preview whenever possible.

Long-running operations must execute in separate background tasks to prevent the interface from freezing.

---

## 8. Core Engine

The core engine is the heart of the software.

### Responsibilities

- Identify the input file format.
- Check conversion compatibility.
- Find the appropriate converter.
- Execute conversions.
- Handle errors.
- Return structured results.
- Communicate progress updates to the interfaces.

### Registry

The registry associates supported formats with their corresponding converters.

Conceptual example:

```python
registry.register(
    source="png",
    target="webp",
    converter=ImageConverter
)
```

Adding a new converter should not require modifying the internal operation of either interface.

---

## 9. Security and Privacy

Security is a major priority of the project.

### Security Requirements

- No file transfers to remote servers during conversions.
- No telemetry by default.
- No silent overwriting of existing files.
- Actual file type verification.
- Path validation.
- File size limits.
- Temporary file management.
- Cleanup after failures.
- Secure archive extraction.
- No automatic execution of downloaded files.
- Protection against malicious paths inside archives.
- URL and network destination validation.

Downloading from the Internet is an intentional exception to the offline-first approach. Local conversion features must remain available without an Internet connection.

---

## 10. Testing

Testing is essential to ensure software reliability.

### Unit Tests

- File format detection.
- Extension validation.
- Conversion verification.
- Error handling.
- Registry functionality.

### Integration Tests

- Image conversion.
- Document conversion.
- Audio and video conversion.
- Data conversion.
- Archive manipulation.
- Multimedia downloading.
- Communication between interfaces and the core engine.

### Edge Cases

- Empty files.
- Corrupted files.
- Incorrect file extensions.
- Unsupported formats.
- Oversized files.
- Insufficient disk space.
- Existing destination files.
- Interrupted conversions.
- Missing external dependencies.

---

## 11. Development Time Estimation

| Development Stage | Estimated Time |
|---|---:|
| Architecture and core engine | X h |
| Images and documents | 10 h |
| Data and spreadsheets | 6 h |
| Audio and video | 8 h |
| Archives | 4 h |
| URL downloading | 7 h |
| CLI | 5 h |
| GUI | 10 h |
| Testing and security | 8 h |
| Documentation and installation | 3 h |
| **Total** | **67 h** |

These estimates may change during development. They represent an initial approximation rather than a fixed commitment.

This estimate covers a first functional version with a controlled scope. More complex formats may require additional development time.

---

## 12. Acceptance Criteria

- [ ] Successful installation on Linux.
- [ ] Functional CLI.
- [ ] Functional GUI.
- [ ] Shared core engine.
- [ ] Image conversions.
- [ ] Document conversions.
- [ ] Spreadsheet conversions.
- [ ] Data conversions.
- [ ] Audio conversions.
- [ ] Video conversions.
- [ ] Archive manipulation.
- [ ] Downloading from supported URLs.
- [ ] Conversion after downloading.
- [ ] Batch processing.
- [ ] Local history.
- [ ] Error handling.
- [ ] Automated tests.
- [ ] Complete documentation.
- [ ] Offline functionality for local conversions.

---

## 13. Future Improvements

These features are not mandatory for V1:

- Support for additional file formats.
- Optimized parallel processing.
- Custom conversion profiles.
- Automatic folder monitoring.
- Advanced batch conversion.
- Conversion plugins.
- Graphical themes.
- Advanced format-specific settings.
- Settings export and import.

---

## 14. Project Philosophy

FileForge aims to become a reliable, extensible, and long-term personal software tool.

The goal is not simply to combine conversion libraries, but to design a complete software application featuring:

- A core engine independent of the interfaces.
- A clean and maintainable architecture.
- Tested features.
- Security considered from the beginning.
- A consistent experience across CLI and GUI.

**Project Name: FileForge**

**V1 Development Goal: Approximately 50–100 hours.**