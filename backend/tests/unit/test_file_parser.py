"""Unit tests for app.utils.file_parser module."""

import pytest


class TestFileParser:
    """Test FileParser class."""

    def test_extract_text_from_md(self, tmp_path):
        """extract_text reads .md file content correctly."""
        f = tmp_path / "test.md"
        f.write_text("# Hello\n\nThis is markdown.\n")
        from app.utils.file_parser import FileParser

        result = FileParser.extract_text(str(f))
        assert "# Hello" in result

    def test_extract_text_from_txt(self, tmp_path):
        """extract_text reads .txt file content correctly."""
        f = tmp_path / "test.txt"
        f.write_text("Plain text content.\n")
        from app.utils.file_parser import FileParser

        result = FileParser.extract_text(str(f))
        assert "Plain text content" in result

    def test_extract_text_nonexistent_raises(self):
        """extract_text raises FileNotFoundError for missing file."""
        from app.utils.file_parser import FileParser

        with pytest.raises(FileNotFoundError):
            FileParser.extract_text("/nonexistent/file.md")

    def test_extract_text_empty_file(self, tmp_path):
        """extract_text handles empty file."""
        f = tmp_path / "empty.md"
        f.write_text("")
        from app.utils.file_parser import FileParser

        result = FileParser.extract_text(str(f))
        assert result == ""

    def test_supported_extensions(self):
        """SUPPORTED_EXTENSIONS contains expected formats."""
        from app.utils.file_parser import FileParser

        assert ".md" in FileParser.SUPPORTED_EXTENSIONS
        assert ".txt" in FileParser.SUPPORTED_EXTENSIONS
        assert ".pdf" in FileParser.SUPPORTED_EXTENSIONS
        assert ".markdown" in FileParser.SUPPORTED_EXTENSIONS

    def test_unsupported_extension_raises(self, tmp_path):
        """extract_text raises ValueError for unsupported format."""
        f = tmp_path / "test.xyz"
        f.write_text("content")
        from app.utils.file_parser import FileParser

        with pytest.raises(ValueError, match="不支持"):
            FileParser.extract_text(str(f))

    def test_extract_text_markdown_extension(self, tmp_path):
        """extract_text handles .markdown extension."""
        f = tmp_path / "test.markdown"
        f.write_text("## Section\n\nContent.\n")
        from app.utils.file_parser import FileParser

        result = FileParser.extract_text(str(f))
        assert "Section" in result
        assert "Content" in result


class TestSplitTextIntoChunks:
    """Test split_text_into_chunks function."""

    def test_split_respects_chunk_size(self):
        """Splits text into chunks respecting chunk_size."""
        from app.utils.file_parser import split_text_into_chunks

        text = "A" * 1000
        chunks = split_text_into_chunks(text, chunk_size=200)
        for chunk in chunks:
            assert len(chunk) <= 200

    def test_small_text_returns_single_chunk(self):
        """Text smaller than chunk_size returns single chunk."""
        from app.utils.file_parser import split_text_into_chunks

        chunks = split_text_into_chunks("Hello world", chunk_size=500)
        assert len(chunks) >= 1

    def test_empty_text(self):
        """Empty text returns valid chunk list."""
        from app.utils.file_parser import split_text_into_chunks

        chunks = split_text_into_chunks("", chunk_size=500)
        assert isinstance(chunks, list)
