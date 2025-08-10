# Annotation Transformer

A Python tool for processing and transforming annotation files from e-readers and PDF annotators. This tool automatically identifies patterns in annotation files (timestamps, titles, separators) and formats them into a clean, readable structure. It is set by default to work with Boox e-reader annotation format.

## Features

- **Pattern Recognition**: Uses regex-based pattern matching to identify timestamps, titles, and note markers
- **Configurable Patterns**: Easy-to-modify YAML configuration for different annotation formats
- **Clean Output**: Automatically formats annotations with proper headers and structure
- **File Processing**: Command-line interface for batch processing annotation files

## Installation

1. Clone this repository:
```bash
git clone https://github.com/yourusername/annotation_tfrm.git
cd annotation_tfrm
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Command Line Interface

Process a single annotation file:
```bash
python file_processor.py input_file.txt
```

This will create a new file `input_file_modified.txt` with the processed annotations.

### Custom Configuration

Modify `annotation_patterns.yaml` to customize pattern recognition:

```yaml
patterns:
  - name: "separator"
    pattern: "-------------------"
  - name: "timestamp"
    pattern: "20[2-3][0-9]-[0-1][0-9]-[0-3][0-9]\\s+[0-2][0-9]:[0-5][0-9]"
  - name: "title_note"
    pattern: "【Note】title"

separator: "-------------------"
```

## Input Format

The tool expects annotation files with the following structure:

```
-------------------
2025-04-01 08:01  |  Page No.: 47
Title of the Section
【Note】title
-------------------
Content of the annotation goes here.
This can span multiple lines.
-------------------
```

## Output Format

The processed output will be:

```
-------------------
[Header] Title of the Section
-------------------
Content of the annotation goes here.
This can span multiple lines.
-------------------
```

## Pattern Types

- **separator**: Marks the boundary between annotation chunks
- **timestamp**: Date and time information (automatically filtered out)
- **title_note**: Special markers that indicate the preceding line is a title
- **title**: Automatically detected titles (lines that precede timestamps or follow title_note markers)

## Examples

See the `examples/` directory for sample input and output files.

## Configuration

### Timestamp Pattern

The timestamp pattern uses regex to match dates and times:
- Years: 2020-2039
- Standard date format: YYYY-MM-DD HH:MM
- Flexible whitespace handling

### Customizing Patterns

You can modify `annotation_patterns.yaml` to match different annotation formats:

1. **Add new pattern types**: Extend the `Pattern` class in `annotation_processor.py`
2. **Modify regex patterns**: Update the pattern strings in the YAML file
3. **Change separators**: Modify the `separator` field

## Development

### Code Structure

- `annotation_processor.py`: Core processing logic and pattern matching
- `file_processor.py`: Command-line interface for file processing
- `annotation_patterns.yaml`: Configuration file for pattern definitions

## Requirements

- Python 3.7+
- PyYAML
