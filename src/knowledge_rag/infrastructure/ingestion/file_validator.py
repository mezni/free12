from dataclasses import dataclass
from pathlib import Path
from typing import ClassVar


@dataclass(frozen=True)
class ValidatedFile:
    filename: str
    extension: str
    content_type: str
    size: int


class FileValidationError(Exception):
    pass


class FileValidator:
    MAX_FILE_SIZE = 20 * 1024 * 1024  # 20 MB

    SUPPORTED_TYPES: ClassVar[dict[str, str]] = {
        ".txt": "text/plain",
        ".md": "text/markdown",
        ".pdf": "application/pdf",
        ".docx": (
            "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
        ),
        ".html": "text/html",
        ".htm": "text/html",
    }

    def validate(
        self,
        filename: str,
        content: bytes,
    ) -> ValidatedFile:
        if not filename or not filename.strip():
            raise FileValidationError("Filename is required")

        extension = Path(filename).suffix.lower()

        if extension not in self.SUPPORTED_TYPES:
            raise FileValidationError(f"Unsupported file extension: {extension}")

        if not content:
            raise FileValidationError("File cannot be empty")

        if len(content) > self.MAX_FILE_SIZE:
            raise FileValidationError("File exceeds maximum size")

        self._validate_signature(extension, content)

        return ValidatedFile(
            filename=Path(filename).name,
            extension=extension,
            content_type=self.SUPPORTED_TYPES[extension],
            size=len(content),
        )

    @staticmethod
    def _validate_signature(
        extension: str,
        content: bytes,
    ) -> None:
        if extension == ".pdf" and not content.startswith(b"%PDF-"):
            raise FileValidationError("Invalid PDF signature")

        if extension == ".docx" and not content.startswith(b"PK\x03\x04"):
            raise FileValidationError("Invalid DOCX signature")
