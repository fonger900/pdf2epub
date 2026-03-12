import pypandoc
import os
from typing import Dict, List, Optional

class EPUBGenerator:
    def __init__(self, title: str, author: str):
        self.title = title
        self.author = author

    def generate_from_markdown(self, markdown_content: str, output_path: str, 
                               resource_path: Optional[str] = None,
                               toc_depth: int = 2):
        """Convert Markdown content to EPUB using Pandoc."""
        
        # Define Pandoc arguments
        extra_args = [
            '--standalone',
            f'--metadata=title:{self.title}',
            f'--metadata=author:{self.author}',
            '--toc',  # Automatically generate Table of Contents
            f'--toc-depth={toc_depth}',
            '--split-level=2' # Use header level 2 as split points for chapters
        ]

        if resource_path:
            extra_args.append(f'--resource-path=.:{resource_path}')

        # Convert using pypandoc
        pypandoc.convert_text(
            markdown_content,
            'epub',
            format='md',
            outputfile=output_path,
            extra_args=extra_args
        )
