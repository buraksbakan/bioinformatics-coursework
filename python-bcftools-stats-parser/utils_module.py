"""
Utilities Module

Helper functions for data extraction, output management, and formatting.

Author: [Your Name]
Student ID: [Your ID]
Date: November 2025
"""

import os
from pathlib import Path


def extract_summary_numbers(sections):
    """
    Extract and format summary numbers from the SN section.
    
    Args:
        sections (dict): Dictionary of parsed sections
        
    Returns:
        str: Formatted summary numbers text
    """
    if 'SN' not in sections:
        return "⚠ No Summary Numbers section found in file"
    
    sn_lines = sections['SN']
    summary_lines = []
    
    # Extract data lines (start with 'SN\t')
    for line in sn_lines:
        if line.startswith('SN\t'):
            parts = line.strip().split('\t')
            if len(parts) >= 3:
                # Format: metric_name: value
                metric = parts[2].strip(':')
                value = parts[3] if len(parts) > 3 else ''
                summary_lines.append(f"{metric:.<50} {value}")
    
    if not summary_lines:
        return "⚠ No data found in Summary Numbers section"
    
    return '\n'.join(summary_lines)


def print_summary_numbers(summary_text):
    """
    Print summary numbers to terminal in a formatted box.
    
    Args:
        summary_text (str): Formatted summary text to display
    """
    print("\n" + "="*70)
    print(" " * 22 + "SUMMARY NUMBERS")
    print("="*70)
    print(summary_text)
    print("="*70 + "\n")


def extract_table_data(section_lines, section_code):
    """
    Extract tabular data from a section.
    
    Filters lines that start with the section code and extracts data columns.
    
    Args:
        section_lines (list): Lines from the section
        section_code (str): Section identifier (e.g., 'TSTV', 'QUAL')
        
    Returns:
        list: List of lists containing parsed data rows
    """
    data = []
    
    for line in section_lines:
        if line.startswith(section_code + '\t'):
            parts = line.strip().split('\t')
            # Remove the section code prefix (first element)
            data.append(parts[1:])
    
    return data


def create_output_folder(output_folder, section_name):
    """
    Create output directory and section-specific subfolder.
    
    Args:
        output_folder (str): Base output directory path
        section_name (str): Name of the section (for subfolder)
        
    Returns:
        str: Path to the created section subfolder
        
    Raises:
        OSError: If directory cannot be created
    """
    try:
        # Create base output folder if it doesn't exist
        Path(output_folder).mkdir(parents=True, exist_ok=True)
        
        # Create section subfolder
        section_path = os.path.join(output_folder, section_name)
        Path(section_path).mkdir(parents=True, exist_ok=True)
        
        return section_path
        
    except OSError as e:
        raise OSError(f"Cannot create directory {section_path}: {e}")
    except Exception as e:
        raise Exception(f"Unexpected error creating directory: {e}")


def save_section_text(section_data, output_path, section_name):
    """
    Save section data to a text file.
    
    Args:
        section_data (list): List of lines containing section data
        output_path (str): Directory path for output file
        section_name (str): Name of the section (for filename)
        
    Raises:
        IOError: If file cannot be written
    """
    try:
        filename = os.path.join(output_path, f"{section_name.lower()}.txt")
        
        with open(filename, 'w', encoding='utf-8') as f:
            f.writelines(section_data)
        
        print(f"  ✓ Text file saved: {filename}")
        
    except IOError as e:
        raise IOError(f"Error writing file {filename}: {e}")
    except Exception as e:
        raise Exception(f"Unexpected error saving text file: {e}")
