# Author : Burak Sertaç Bakan
# Date : 3 November 2025
# Purpose : Parse the files through command line

import argparse
import os

def parse_arguments():
    """
    Parse command line arguments for the BCFtools stats parser.
    
    Returns:
        argparse.Namespace: Parsed arguments containing input_file, output_folder,
                           and section flags
    """
    parser = argparse.ArgumentParser(
        description='Parse BCFtools-stats files and generate reports and plots.',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py inputFile outputFolder
  python main.py inputFile outputFolder -sn
  python main.py inputFile outputFolder -psc -st
  python main.py inputFile outputFolder -all

Available Sections:
  SN             Summary numbers only (always displayed)
  TSTV           Transitions/Transversions
  SiS            Singleton stats
  AF             Allele Frequency
  QUAL           Quality stats
  IDD            InDel Distribution
  ST             Substitution Types
  DP             Depth Distribution
  PSC            Per-Sample Counts
  PSI            Per-Sample Indels
  HWE            Hardy-Weinberg Equilibrium
  ALL            Process all sections
        """
    )
    
    # Required arguments
    parser.add_argument(
        'input_file',
        help='Input BCFtools-stats file (.vchk)'
    )
    
    parser.add_argument(
        'output_folder',
        help='Output directory for results'
    )
    
    # Optional section arguments (case-insensitive)
    parser.add_argument('-sn', action='store_true',
                       help='Print summary numbers only (default if no flags given)')
    parser.add_argument('-tstv', action='store_true',
                       help='Process Transitions/Transversions section')
    parser.add_argument('-sis', action='store_true',
                       help='Process Singleton stats section')
    parser.add_argument('-af', action='store_true',
                       help='Process Allele Frequency section')
    parser.add_argument('-qual', action='store_true',
                       help='Process Quality stats section')
    parser.add_argument('-idd', action='store_true',
                       help='Process InDel Distribution section')
    parser.add_argument('-st', action='store_true',
                       help='Process Substitution Types section')
    parser.add_argument('-dp', action='store_true',
                       help='Process Depth Distribution section')
    parser.add_argument('-psc', action='store_true',
                       help='Process Per-Sample Counts section')
    parser.add_argument('-psi', action='store_true',
                       help='Process Per-Sample Indels section')
    parser.add_argument('-hwe', action='store_true',
                       help='Process Hardy-Weinberg Equilibrium section')
    parser.add_argument('-all', action='store_true',
                       help='Process all sections')
    
    # Version
    parser.add_argument('-v', '--version', action='version',
                       version='BCFtools Stats Parser 1.0.0')
    
    return parser.parse_args()


def read_vchk_file(input_file):
    """
    Read the BCFtools-stats .vchk file.
    
    Args:
        input_file (str): Path to the input .vchk file
        
    Returns:
        list: List of lines from the file
        
    Raises:
        FileNotFoundError: If input file doesn't exist
        IOError: If file cannot be read
        ValueError: If file is empty
    """
    try:
        # Validate file exists
        if not os.path.exists(input_file):
            raise FileNotFoundError(f"Input file not found: {input_file}")
        
        # Warn if not .vchk extension
        if not input_file.endswith('.vchk'):
            print(f"⚠ Warning: File doesn't have .vchk extension: {input_file}")
        
        # Read file
        with open(input_file, 'r', encoding='utf-8') as f:
            lines = f.readlines()
        
        # Validate not empty
        if not lines:
            raise ValueError(f"Input file is empty: {input_file}")
        
        print(f"✓ Successfully read {len(lines)} lines")
        return lines
        
    except FileNotFoundError as e:
        raise FileNotFoundError(str(e))
    except IOError as e:
        raise IOError(f"Error reading file {input_file}: {e}")
    except Exception as e:
        raise Exception(f"Unexpected error reading file: {e}")


def parse_sections(lines):
    """
    Parse the vchk file lines into distinct sections.
    
    Each section starts with a line like:
    # SN, Summary numbers:
    # TSTV, Transitions/Transversions:
    
    Args:
        lines (list): List of lines from the vchk file
        
    Returns:
        dict: Dictionary with section names as keys and lists of lines as values
              Format: {'SN': [lines], 'TSTV': [lines], ...}
    """
    sections = {}
    current_section = None
    current_data = []
    
    # Known valid section codes from BCFtools-stats
    valid_sections = ['ID', 'SN', 'TSTV', 'SiS', 'AF', 'QUAL', 
                     'IDD', 'ST', 'DP', 'PSC', 'PSI', 'HWE']
    
    for line in lines:
        # Check if this line marks a section header
        if line.startswith('#'):
            # Extract potential section code
            parts = line.strip().split(',')[0].split('\t')
            potential_section = parts[0].replace('#', '').strip()
            
            # If it's a valid section code
            if potential_section in valid_sections:
                # Save previous section if exists
                if current_section is not None and current_data:
                    sections[current_section] = current_data
                
                # Start new section
                current_section = potential_section
                current_data = [line]
                continue
        
        # Add line to current section
        if current_section is not None:
            current_data.append(line)
    
    # Save the last section
    if current_section is not None and current_data:
        sections[current_section] = current_data
    
    print(f"✓ Parsed {len(sections)} sections: {', '.join(sections.keys())}")
    return sections