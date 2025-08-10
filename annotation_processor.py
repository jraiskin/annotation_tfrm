#!/usr/bin/env python3

import yaml
import re
from typing import List, Dict, Literal, Optional
from dataclasses import dataclass


@dataclass(frozen=True)
class Pattern:
    name: Literal['separator', 'timestamp', 'title_note']
    pattern: str

    def __post_init__(self):
        if not self.name or not self.pattern:
            raise ValueError('name and pattern are required fields')
        if self.name not in ['separator', 'timestamp', 'title_note']:
            raise ValueError(f'name must be one of: separator, timestamp, title_note. got {self.name}')

def load_config(config_path: str) -> Optional[Dict]:
    try:
        with open(config_path, 'r', encoding='utf-8') as f:
            return yaml.safe_load(f)
    except Exception as e:
        print(f"Error loading patterns: {e}")
        return None

def load_patterns(config: Dict) -> List[Pattern]:
    return [Pattern(**pattern) for pattern in config.get('patterns', [])]

def load_separator(config: Dict) -> str:
    return config.get('separator')

def process_title(line: str) -> str:
    title_prefix = '[Header]'
    return f'{title_prefix} {line}'

def process_annotation_str(content: str, config_path: str = "annotation_patterns.yaml") -> str:
    """Process annotation content using pattern matching.
    
    Args:
        content: Raw annotation text to process
        config_path: Path to YAML configuration file
        
    Returns:
        Processed annotation text with formatted headers and cleaned structure
    """
    content = content.strip()
    config = load_config(config_path)
    if config is None:
        raise ValueError(f"Failed to load configuration from {config_path}")
    patterns = load_patterns(config)
    separator = load_separator(config)
    
    # Split content into chunks
    chunks = content.split(separator)
    
    processed_chunks = ['\n']
    for chunk in chunks:
        if not chunk:
            continue
        processed_lines = []
        processed_line = ''
        # identify patterns in each chunk
        matched_pattern_idxs = {}
        for idx, line in enumerate(chunk.split('\n')):
            for pattern in patterns:
                if pattern.name == 'timestamp':
                    # Use regex matching for timestamp patterns
                    if re.match(pattern.pattern, line):
                        matched_pattern_idxs[idx] = pattern.name
                        break
                else:
                    # Use startswith for other patterns
                    if line.startswith(pattern.pattern):
                        matched_pattern_idxs[idx] = pattern.name
                        break
        if matched_pattern_idxs.get(2, None) == 'timestamp':
            matched_pattern_idxs[1] = 'title'
        
        title_note_idxs = [
            idx 
            for (idx, pattern) in matched_pattern_idxs.items() 
            if pattern == 'title_note'
        ]
        for idx in title_note_idxs:
            matched_pattern_idxs[idx - 1] = 'title'

        for idx, line in enumerate(chunk.split('\n')):
            matched_pattern = matched_pattern_idxs.get(idx, None)
            if not line:
                continue
            if matched_pattern is not None:
                processed_line = ''
            if matched_pattern in ('timestamp', 'title_note'):
                continue
            line = ' '.join(line.split(' ')).replace('  ', ' ')
            if matched_pattern == 'title':
                processed_lines.append(process_title(line) + '\n')
            else:
                if matched_pattern_idxs.get(idx + 1, None) is None:
                    processed_lines.append(line)
            if idx == len(chunk.split('\n')) - 2:
                processed_lines.append('\n')
        processed_chunks.append('\n' + ''.join(processed_lines))
    
    return separator.join(processed_chunks)

def test_process_annotation_str():
    content = """
-------------------
2025-04-01 08:01  |  Page No.: 47
Expanding the Circle of Influence
【Note】title
-------------------
The "Have's" and the "Be's" 
2025-04-02 07:46  |  Page No.: 49
The "Have's" and the "Be's"
【Note】title
-------------------
2025-04-02 07:48  |  Page No.: 49
One way to determine which circle our concern is in is to distinguish between the have's 
and the be's. The Circle of Concern is filled with the have's 
"I'll be happy when I have my house paid off." 
"If only I had a boss who wasn't such a dictator." 
"If only I had a more patient husband."
-------------------
2025-04-02 07:48  |  Page No.: 49
The Circle of Influence is filled with the be's -- I can be more patient, be wise, be loving. 
It's the character focus. Anytime we think the problem is "out there," that thought is the 
problem. We empower what's out there to control us. The change paradigm is "outsidein" -- what's out there has to change before we can change.
-------------------
The Other End of the Stick 
2025-04-02 07:53  |  Page No.: 50
The Other End of the Stick
【Note】title
-------------------
    """
    processed_content = process_annotation_str(content)
    print(processed_content)

def main():
    test_process_annotation_str()

if __name__ == "__main__":
    main()
