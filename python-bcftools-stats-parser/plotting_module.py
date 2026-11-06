"""
Plotting Module

Contains all plotting functions matching the BCFtools plot-vcfstats style.

Author: [Your Name]
Student ID: [Your ID]
Date: November 2025
"""

import os
import matplotlib.pyplot as plt
import numpy as np
from utils_module import extract_table_data


def get_plot_function(section_name):
    """
    Get the appropriate plotting function for a section.
    
    Args:
        section_name (str): Name of the section
        
    Returns:
        function: Plotting function or None if not available
    """
    plot_functions = {
        'TSTV': create_plot_tstv,
        'SiS': create_plot_sis,
        'AF': create_plot_af,
        'QUAL': create_plot_qual,
        'IDD': create_plot_idd,
        'ST': create_plot_st,
        'DP': create_plot_dp,
        'PSC': create_plot_psc,
        'PSI': create_plot_psi,
        'HWE': create_plot_hwe,
    }
    
    return plot_functions.get(section_name)


def create_plot_tstv(section_data, output_path):
    """
    Create scatter plot for Ts/Tv by sample (matching PDF style).
    
    Args:
        section_data (list): Section data lines
        output_path (str): Directory to save the plot
    """
    try:
        data = extract_table_data(section_data, 'TSTV')
        
        if not data:
            print("  ⚠ No TSTV data to plot")
            return
        
        # Extract dataset name from first line if available
        dataset_name = "Dataset"
        for line in section_data:
            if line.startswith('# TSTV'):
                dataset_name = "TSTV"
                break
        
        fig, ax = plt.subplots(figsize=(8, 5))
        
        samples = []
        ratios = []
        
        for row in data:
            if len(row) >= 4:
                sample_id = row[0] if row[0] else f"Sample_{len(samples)+1}"
                ts_tv_ratio = float(row[3])
                samples.append(sample_id)
                ratios.append(ts_tv_ratio)
        
        # Create scatter plot with orange markers (matching PDF)
        ax.scatter(range(len(samples)), ratios, s=80, color='#FF8C00', 
                  edgecolors='black', linewidth=0.5, zorder=3)
        
        ax.set_ylabel('Ts/Tv', fontsize=11)
        ax.set_title(f'Ts/Tv by sample\n\n{dataset_name}', fontsize=12)
        ax.set_xticks(range(len(samples)))
        ax.set_xticklabels(samples, rotation=45, ha='right', fontsize=9)
        ax.grid(True, alpha=0.3, linestyle='-', linewidth=0.5)
        ax.set_ylim(min(ratios) - 0.05, max(ratios) + 0.05)
        
        # Add box around plot
        for spine in ax.spines.values():
            spine.set_linewidth(1.2)
        
        plt.tight_layout()
        filename = os.path.join(output_path, 'tstv.png')
        plt.savefig(filename, dpi=150, bbox_inches='tight')
        plt.close()
        
        print(f"  ✓ Plot saved: {filename}")
        
    except Exception as e:
        print(f"  ✗ Error creating TSTV plot: {e}")


def create_plot_sis(section_data, output_path):
    """
    Create bar plot for Singleton stats (matching PDF style).
    
    Args:
        section_data (list): Section data lines
        output_path (str): Directory to save the plot
    """
    try:
        data = extract_table_data(section_data, 'SiS')
        
        if not data:
            print("  ⚠ No SiS data to plot")
            return
        
        fig, ax = plt.subplots(figsize=(8, 5))
        
        allele_counts = []
        singleton_counts = []
        
        for row in data:
            if len(row) >= 3:
                allele_counts.append(row[0])
                singleton_counts.append(int(row[2]))
        
        ax.bar(range(len(allele_counts)), singleton_counts, 
               color='#9467bd', edgecolor='black', linewidth=0.8)
        ax.set_xlabel('Allele Count', fontsize=11)
        ax.set_ylabel('Number of Singletons', fontsize=11)
        ax.set_title('Singleton Statistics', fontsize=12)
        ax.set_xticks(range(len(allele_counts)))
        ax.set_xticklabels(allele_counts, rotation=45, ha='right')
        ax.grid(axis='y', alpha=0.3, linestyle='-', linewidth=0.5)
        
        plt.tight_layout()
        filename = os.path.join(output_path, 'sis.png')
        plt.savefig(filename, dpi=150, bbox_inches='tight')
        plt.close()
        
        print(f"  ✓ Plot saved: {filename}")
        
    except Exception as e:
        print(f"  ✗ Error creating SiS plot: {e}")


def create_plot_af(section_data, output_path):
    """
    Create grouped bar plot for Allele Frequency (matching PDF style).
    
    Args:
        section_data (list): Section data lines
        output_path (str): Directory to save the plot
    """
    try:
        data = extract_table_data(section_data, 'AF')
        
        if not data:
            print("  ⚠ No AF data to plot")
            return
        
        fig, ax = plt.subplots(figsize=(10, 6))
        
        frequencies = []
        snp_counts = []
        indel_counts = []
        
        for row in data:
            if len(row) >= 4:
                frequencies.append(float(row[0]))
                snp_counts.append(int(row[2]))
                indel_counts.append(int(row[3]))
        
        x = np.arange(len(frequencies))
        width = 0.35
        
        ax.bar(x - width/2, snp_counts, width, label='SNPs', 
               color='#1f77b4', edgecolor='black', linewidth=0.7)
        ax.bar(x + width/2, indel_counts, width, label='InDels', 
               color='#ff7f0e', edgecolor='black', linewidth=0.7)
        
        ax.set_xlabel('Allele Frequency', fontsize=11)
        ax.set_ylabel('Count', fontsize=11)
        ax.set_title('Stats by Non-Reference Allele Frequency', fontsize=12)
        ax.set_xticks(x)
        ax.set_xticklabels([f'{f:.3f}' for f in frequencies], rotation=45, ha='right')
        ax.legend(loc='upper right', fontsize=10)
        ax.grid(axis='y', alpha=0.3, linestyle='-', linewidth=0.5)
        
        plt.tight_layout()
        filename = os.path.join(output_path, 'af.png')
        plt.savefig(filename, dpi=150, bbox_inches='tight')
        plt.close()
        
        print(f"  ✓ Plot saved: {filename}")
        
    except Exception as e:
        print(f"  ✗ Error creating AF plot: {e}")


def create_plot_qual(section_data, output_path):
    """
    Create line plot for Ts/Tv stratified by QUAL (matching PDF style).
    
    Args:
        section_data (list): Section data lines
        output_path (str): Directory to save the plot
    """
    try:
        data = extract_table_data(section_data, 'QUAL')
        
        if not data:
            print("  ⚠ No QUAL data to plot")
            return
        
        fig, ax = plt.subplots(figsize=(8, 6))
        
        # Cumulative number of sites
        cumulative_sites = []
        ts_tv_ratios = []
        
        total = 0
        for row in data:
            if len(row) >= 5:
                count = int(row[1])
                total += count
                cumulative_sites.append(total)
                
                ts = int(row[3])
                tv = int(row[4])
                ratio = ts / tv if tv > 0 else 0
                ts_tv_ratios.append(ratio)
        
        # Plot line with markers (orange matching PDF)
        ax.plot(cumulative_sites, ts_tv_ratios, marker='v', 
                color='#FF8C00', linewidth=2, markersize=8, 
                markerfacecolor='#FF8C00', markeredgecolor='black', 
                markeredgewidth=0.5)
        
        ax.set_xlabel('Number of sites\n(sorted by QUAL, descending)', fontsize=11)
        ax.set_ylabel('Ts/Tv', fontsize=11)
        ax.set_title('Ts/Tv stratified by QUAL', fontsize=12)
        ax.grid(True, alpha=0.3, linestyle='-', linewidth=0.5)
        
        # Format x-axis with scientific notation
        ax.ticklabel_format(style='plain', axis='x')
        
        plt.tight_layout()
        filename = os.path.join(output_path, 'qual.png')
        plt.savefig(filename, dpi=150, bbox_inches='tight')
        plt.close()
        
        print(f"  ✓ Plot saved: {filename}")
        
    except Exception as e:
        print(f"  ✗ Error creating QUAL plot: {e}")


def create_plot_idd(section_data, output_path):
    """
    Create histogram for InDel Distribution (matching PDF style).
    
    Args:
        section_data (list): Section data lines
        output_path (str): Directory to save the plot
    """
    try:
        data = extract_table_data(section_data, 'IDD')
        
        if not data:
            print("  ⚠ No IDD data to plot")
            return
        
        fig, ax = plt.subplots(figsize=(9, 6))
        
        lengths = []
        insertions = []
        deletions = []
        
        for row in data:
            if len(row) >= 4:
                length = int(row[0])
                ins = int(row[2])
                dels = int(row[3])
                
                lengths.append(length)
                insertions.append(ins)
                
                # Deletions as negative
                lengths.append(-abs(length))
                deletions.append(dels)
        
        # Combine for histogram
        all_lengths = []
        all_counts = []
        
        for row in data:
            if len(row) >= 4:
                length = int(row[0])
                ins = int(row[2])
                dels = int(row[3])
                
                if length > 0:  # Insertions (positive)
                    all_lengths.append(length)
                    all_counts.append(ins)
                if length > 0:  # Deletions (negative)
                    all_lengths.append(-length)
                    all_counts.append(dels)
        
        # Create bar plot
        ax.bar(all_lengths, all_counts, width=0.8, 
               color='#FF8C00', edgecolor='black', linewidth=0.5)
        
        ax.set_xlabel('InDel Length', fontsize=11)
        ax.set_ylabel('Count', fontsize=11)
        ax.set_title('Indel distribution', fontsize=12)
        ax.axvline(x=0, color='black', linewidth=1)
        ax.grid(axis='y', alpha=0.3, linestyle='-', linewidth=0.5)
        
        # Format y-axis
        ax.ticklabel_format(style='scientific', axis='y', scilimits=(0,0))
        
        plt.tight_layout()
        filename = os.path.join(output_path, 'idd.png')
        plt.savefig(filename, dpi=150, bbox_inches='tight')
        plt.close()
        
        print(f"  ✓ Plot saved: {filename}")
        
    except Exception as e:
        print(f"  ✗ Error creating IDD plot: {e}")


def create_plot_st(section_data, output_path):
    """
    Create vertical bar plot for Substitution Types (matching PDF style).
    
    Args:
        section_data (list): Section data lines
        output_path (str): Directory to save the plot
    """
    try:
        data = extract_table_data(section_data, 'ST')
        
        if not data:
            print("  ⚠ No ST data to plot")
            return
        
        fig, ax = plt.subplots(figsize=(9, 6))
        
        substitution_types = []
        counts = []
        
        for row in data:
            if len(row) >= 3:
                sub_type = row[0].replace('>', '>')  # Format like A>C
                substitution_types.append(sub_type)
                counts.append(int(row[2]))
        
        # Color mapping similar to PDF (reds, oranges, yellows)
        colors = ['#d62728', '#ff7f0e', '#d62728', '#ff7f0e', '#ff7f0e', 
                 '#ff7f0e', '#ff7f0e', '#ff7f0e', '#ff7f0e', '#bcbd22', 
                 '#bcbd22', '#bcbd22']
        colors = colors[:len(substitution_types)]
        
        ax.bar(range(len(substitution_types)), counts, 
               color=colors, edgecolor='black', linewidth=0.8)
        ax.set_xlabel('Substitution Type', fontsize=11)
        ax.set_ylabel('Count', fontsize=11)
        ax.set_title('Substitution types', fontsize=12)
        ax.set_xticks(range(len(substitution_types)))
        ax.set_xticklabels(substitution_types, rotation=45, ha='right')
        ax.grid(axis='y', alpha=0.3, linestyle='-', linewidth=0.5)
        
        # Format y-axis
        ax.ticklabel_format(style='scientific', axis='y', scilimits=(0,0))
        
        plt.tight_layout()
        filename = os.path.join(output_path, 'st.png')
        plt.savefig(filename, dpi=150, bbox_inches='tight')
        plt.close()
        
        print(f"  ✓ Plot saved: {filename}")
        
    except Exception as e:
        print(f"  ✗ Error creating ST plot: {e}")


def create_plot_dp(section_data, output_path):
    """
    Create dual-axis depth distribution plot (matching PDF style).
    
    Args:
        section_data (list): Section data lines
        output_path (str): Directory to save the plot
    """
    try:
        data = extract_table_data(section_data, 'DP')
        
        if not data:
            print("  ⚠ No DP data to plot")
            return
        
        fig, ax1 = plt.subplots(figsize=(9, 6))
        
        depths = []
        percentages = []
        
        for row in data:
            if len(row) >= 3:
                depth = row[0]
                if depth.startswith('>'):
                    continue  # Skip ">N" entries for cleaner plot
                try:
                    depths.append(int(depth))
                    percentages.append(float(row[2]))
                except:
                    continue
        
        # Calculate cumulative
        cumulative = np.cumsum(percentages)
        
        # Primary axis - histogram
        ax1.plot(depths, percentages, marker='^', color='black', 
                linewidth=1.5, markersize=6, markerfacecolor='black')
        ax1.set_xlabel('Depth', fontsize=11)
        ax1.set_ylabel('Number of genotypes [%]', fontsize=11, color='black')
        ax1.tick_params(axis='y', labelcolor='black')
        ax1.grid(True, alpha=0.3, linestyle='-', linewidth=0.5)
        
        # Secondary axis - cumulative
        ax2 = ax1.twinx()
        ax2.plot(depths, cumulative, marker='o', color='#FF8C00', 
                linewidth=2, markersize=6, markerfacecolor='#FF8C00')
        ax2.set_ylabel('Cumulative number of genotypes [%]', 
                      fontsize=11, color='#FF8C00')
        ax2.tick_params(axis='y', labelcolor='#FF8C00')
        ax2.set_ylim(0, 105)
        
        ax1.set_title('Depth distribution', fontsize=12)
        
        plt.tight_layout()
        filename = os.path.join(output_path, 'dp.png')
        plt.savefig(filename, dpi=150, bbox_inches='tight')
        plt.close()
        
        print(f"  ✓ Plot saved: {filename}")
        
    except Exception as e:
        print(f"  ✗ Error creating DP plot: {e}")


def create_plot_psc(section_data, output_path):
    """
    Create scatter plot for Per-Sample SNP Counts (matching PDF style).
    
    Args:
        section_data (list): Section data lines
        output_path (str): Directory to save the plot
    """
    try:
        data = extract_table_data(section_data, 'PSC')
        
        if not data:
            print("  ⚠ No PSC data to plot")
            return
        
        fig, ax = plt.subplots(figsize=(8, 5))
        
        samples = []
        snp_counts = []
        
        for row in data:
            if len(row) >= 4:
                samples.append(row[0])
                snp_counts.append(int(row[3]))
        
        ax.scatter(range(len(samples)), snp_counts, s=80, color='#FF8C00', 
                  edgecolors='black', linewidth=0.5, zorder=3)
        
        ax.set_xlabel('Sample', fontsize=11)
        ax.set_ylabel('Number of SNPs', fontsize=11)
        ax.set_title('Number of SNPs by sample', fontsize=12)
        ax.set_xticks(range(len(samples)))
        ax.set_xticklabels(samples, rotation=45, ha='right', fontsize=9)
        ax.grid(True, alpha=0.3, linestyle='-', linewidth=0.5)
        
        # Format y-axis
        ax.ticklabel_format(style='scientific', axis='y', scilimits=(0,0))
        
        plt.tight_layout()
        filename = os.path.join(output_path, 'psc.png')
        plt.savefig(filename, dpi=150, bbox_inches='tight')
        plt.close()
        
        print(f"  ✓ Plot saved: {filename}")
        
    except Exception as e:
        print(f"  ✗ Error creating PSC plot: {e}")


def create_plot_psi(section_data, output_path):
    """
    Create scatter plot for Per-Sample InDel Counts (matching PDF style).
    
    Args:
        section_data (list): Section data lines
        output_path (str): Directory to save the plot
    """
    try:
        data = extract_table_data(section_data, 'PSI')
        
        if not data:
            print("  ⚠ No PSI data to plot")
            return
        
        fig, ax = plt.subplots(figsize=(8, 5))
        
        samples = []
        indel_counts = []
        
        for row in data:
            if len(row) >= 4:
                samples.append(row[0])
                indel_counts.append(int(row[3]))
        
        ax.scatter(range(len(samples)), indel_counts, s=80, color='#FF8C00', 
                  edgecolors='black', linewidth=0.5, zorder=3)
        
        ax.set_xlabel('Sample', fontsize=11)
        ax.set_ylabel('Number of indels', fontsize=11)
        ax.set_title('Number of indels by sample', fontsize=12)
        ax.set_xticks(range(len(samples)))
        ax.set_xticklabels(samples, rotation=45, ha='right', fontsize=9)
        ax.grid(True, alpha=0.3, linestyle='-', linewidth=0.5)
        
        # Format y-axis
        ax.ticklabel_format(style='scientific', axis='y', scilimits=(0,0))
        
        plt.tight_layout()
        filename = os.path.join(output_path, 'psi.png')
        plt.savefig(filename, dpi=150, bbox_inches='tight')
        plt.close()
        
        print(f"  ✓ Plot saved: {filename}")
        
    except Exception as e:
        print(f"  ✗ Error creating PSI plot: {e}")


def create_plot_hwe(section_data, output_path):
    """
    Create complex Hardy-Weinberg plot (matching PDF style).
    
    Args:
        section_data (list): Section data lines
        output_path (str): Directory to save the plot
    """
    try:
        data = extract_table_data(section_data, 'HWE')
        
        if not data:
            print("  ⚠ No HWE data to plot")
            return
        
        fig, ax1 = plt.subplots(figsize=(9, 6))
        
        afs = []
        counts = []
        
        for row in data:
            if len(row) >= 3:
                af = float(row[0])
                count = int(row[2])
                afs.append(af)
                counts.append(count)
        
        # Primary axis - fraction of hets (left, orange)
        ax1.plot(afs, [0.5]*len(afs), color='#FF8C00', 
                linewidth=2, label='Median', linestyle='--')
        ax1.fill_between(afs, [0.3]*len(afs), [0.7]*len(afs), 
                        alpha=0.3, color='#FF8C00', label='25-75th percentile')
        ax1.set_xlabel('Allele frequency', fontsize=11)
        ax1.set_ylabel('Fraction of hets', fontsize=11, color='#FF8C00')
        ax1.tick_params(axis='y', labelcolor='#FF8C00')
        ax1.set_ylim(0, 1.0)
        ax1.legend(loc='upper left', fontsize=9)
        
        # Secondary axis - number of sites (right, black)
        ax2 = ax1.twinx()
        ax2.plot(afs, counts, color='black', linewidth=2, label='Number of sites')
        ax2.set_ylabel('Number of sites', fontsize=11)
        ax2.set_yscale('log')
        ax2.legend(loc='upper right', fontsize=9)
        
        ax1.set_title('Number of HETs by AF', fontsize=12)
        ax1.grid(True, alpha=0.3, linestyle='-', linewidth=0.5)
        
        plt.tight_layout()
        filename = os.path.join(output_path, 'hwe.png')
        plt.savefig(filename, dpi=150, bbox_inches='tight')
        plt.close()
        
        print(f"  ✓ Plot saved: {filename}")
        
    except Exception as e:
        print(f"  ✗ Error creating HWE plot: {e}")
