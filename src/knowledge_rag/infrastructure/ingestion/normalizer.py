import re


class DocumentNormalizer:
    def normalize(self, text: str) -> str:
        if not text:
            return ""

        # Normalize line endings.
        text = text.replace("\r\n", "\n")
        text = text.replace("\r", "\n")

        # Remove null characters.
        text = text.replace("\x00", "")

        # Remove trailing whitespace per line.
        lines = [line.rstrip() for line in text.split("\n")]

        text = "\n".join(lines)

        # Collapse excessive blank lines.
        text = re.sub(r"\n{3,}", "\n\n", text)

        return text.strip()
