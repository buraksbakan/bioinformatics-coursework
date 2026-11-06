#!/usr/bin/env python3
"""
BCFtools Stats Parser - Main Entry Point

This script parses BCFtools-stats output files (.vchk) and generates:
- Summary numbers printed to terminal (ALWAYS)
- Text files containing extracted section data (optional)
- Visualization plots for each section (optional)

Usage Examples:
    python main.py inputFile outputFolder
    python main.py inputFile outputFolder -sn
    python main.py inputFile outputFolder -psc -st
    python main.py inputFile outputFolder -all

Author: [Your Name]
Student ID: [Your ID]
Date: November 2025
Version: 1.0.0
"""

import sys
import os
from parser_module import parse_arguments, read_vchk_file, parse_sections
from utils_module import (
    extract_summary_numbers, 
    print_summary_numbers,
    create_output_folder,
    save_section_text
)
from plotting_module import get_plot_function


def determine_sections_to_process(args):
    """
    Determine which sections to process based on command line arguments.
    
    Args:
        args (argparse.Namespace): Parsed command line arguments
        
    Returns:
        list: List of section names to process, empty list if only SN requested
    """
    # Check if ANY section flags are provided (excluding -sn which is default)
    any_section_flag = (args.tstv or args.sis or args.af or args.qual or 
                       args.idd or args.st or args.dp or args.psc or 
                       args.psi or args.hwe or args.all)
    
    # If no section flags OR only -sn flag, return empty list
    # This means: only print summary and exit
    if not any_section_flag or (args.sn and not any_section_flag):
        return []
    
    sections_to_process = []
    
    # If -all flag is set, process all sections
    if args.all:
        sections_to_process = ['TSTV', 'SiS', 'AF', 'QUAL', 'IDD', 
                              'ST', 'DP', 'PSC', 'PSI', 'HWE']
    else:
        # Process only the requested sections
        if args.tstv:
            sections_to_process.append('TSTV')
        if args.sis:
            sections_to_process.append('SiS')
        if args.af:
            sections_to_process.append('AF')
        if args.qual:
            sections_to_process.append('QUAL')
        if args.idd:
            sections_to_process.append('IDD')
        if args.st:
            sections_to_process.append('ST')
        if args.dp:
            sections_to_process.append('DP')
        if args.psc:
            sections_to_process.append('PSC')
        if args.psi:
            sections_to_process.append('PSI')
        if args.hwe:
            sections_to_process.append('HWE')
    
    return sections_to_process


def process_section(section_name, section_data, output_folder):
    """
    Process a single section: create subfolder, save text file, and generate plot.
    
    Args:
        section_name (str): Name of the section (e.g., 'TSTV', 'QUAL')
        section_data (list): List of lines containing section data
        output_folder (str): Base output directory path
    """
    try:
        print(f"\nProcessing section: {section_name}")
        
        # Create output subfolder
        section_path = create_output_folder(output_folder, section_name)
        
        # Save text file
        save_section_text(section_data, section_path, section_name)
        
        # Create plot
        plot_function = get_plot_function(section_name)
        if plot_function:
            plot_function(section_data, section_path)
        else:
            print(f"  ⚠ No plotting function available for {section_name}")
        
        print(f"✓ Section {section_name} processed successfully")
        
    except Exception as e:
        print(f"✗ Error processing section {section_name}: {e}", file=sys.stderr)


def main():
    """
    Main function to orchestrate the BCFtools-stats file parsing.
    
    Workflow:
    1. Parse command line arguments
    2. Read and parse input file
    3. ALWAYS print summary numbers to terminal
    4. If sections requested: process them (text files + plots)
    5. If no sections requested: exit after printing summary
    """
    try:
        # Print header
        print("\n" + "="*70)
        print(" "*20 + "BCFtools Stats Parser v1.0.0")
        print("="*70)
        
        # Parse command line arguments
        args = parse_arguments()
        
        # Validate input file exists
        if not os.path.exists(args.input_file):
            print(f"\n✗ Error: Input file not found: {args.input_file}", file=sys.stderr)
            sys.exit(1)
        
        # Read and parse input file
        print(f"\n📂 Reading input file: {args.input_file}")
        lines = read_vchk_file(args.input_file)
        
        print("\n🔍 Parsing sections...")
        sections = parse_sections(lines)
        
        if not sections:
            print("\n✗ Error: No valid sections found in input file", file=sys.stderr)
            sys.exit(1)
        
        # ===================================================================
        # ALWAYS PRINT SUMMARY NUMBERS (Required for all cases)
        # ===================================================================
        print("\n📊 Extracting summary numbers...")
        summary = extract_summary_numbers(sections)
        print_summary_numbers(summary)
        
        # ===================================================================
        # Determine which sections to process
        # ===================================================================
        sections_to_process = determine_sections_to_process(args)
        
        # If no sections to process, exit here (only summary was needed)
        if not sections_to_process:
            print("ℹ️  Summary numbers printed. No additional sections requested.")
            print("   To process sections, use flags like: -psc -st or -all")
            print("\n" + "="*70)
            print("✓ Processing complete!")
            print("="*70 + "\n")
            sys.exit(0)
        
        # ===================================================================
        # Process requested sections (text files + plots)
        # ===================================================================
        print(f"\n📈 Processing {len(sections_to_process)} section(s): {', '.join(sections_to_process)}")
        print(f"📁 Output directory: {args.output_folder}")
        
        processed_count = 0
        skipped_count = 0
        
        for section in sections_to_process:
            if section in sections:
                process_section(section, sections[section], args.output_folder)
                processed_count += 1
            else:
                print(f"\n⚠ Warning: Section '{section}' not found in input file (skipping)")
                skipped_count += 1
        
        # Final summary
        print("\n" + "="*70)
        print(f"✓ Processing complete!")
        print(f"  • Summary numbers: Printed to terminal")
        print(f"  • Sections processed: {processed_count}")
        if skipped_count > 0:
            print(f"  • Sections skipped: {skipped_count}")
        print(f"  • Output location: {os.path.abspath(args.output_folder)}")
        print("="*70 + "\n")
        
    except FileNotFoundError as e:
        print(f"\n✗ File Error: {e}", file=sys.stderr)
        sys.exit(1)
    
    except ValueError as e:
        print(f"\n✗ Value Error: {e}", file=sys.stderr)
        sys.exit(1)
    
    except IOError as e:
        print(f"\n✗ I/O Error: {e}", file=sys.stderr)
        sys.exit(1)
    
    except KeyboardInterrupt:
        print("\n\n⚠ Process interrupted by user", file=sys.stderr)
        sys.exit(130)
    
    except Exception as e:
        print(f"\n✗ Unexpected error: {e}", file=sys.stderr)
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
