"""
Generate Publication-Quality Figures for Malaria HDT Pipeline
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

BASE_DIR = Path(__file__).parent.parent

# Set publication style
plt.style.use('seaborn-v0_8-whitegrid')
plt.rcParams.update({
    'font.family': 'sans-serif',
    'font.size': 11,
    'axes.titlesize': 14,
    'axes.labelsize': 12,
    'figure.dpi': 300
})

# Severity color palette
SEVERITY_COLORS = {
    'Cerebral': '#8B0000',    # Dark red
    'Severe': '#FF4500',      # Orange red
    'Protective': '#228B22',  # Forest green
    'Both': '#4169E1'         # Royal blue
}

def figure1_target_prioritization():
    """Top 20 targets by composite score, colored by severity."""
    print("Generating Figure 1: Target Prioritization...")
    
    df = pd.read_csv(BASE_DIR / 'outputs' / 'tables' / 'targets_ranked.csv')
    top20 = df.head(20).copy()
    
    fig, ax = plt.subplots(figsize=(12, 8))
    
    colors = [SEVERITY_COLORS.get(s, '#808080') for s in top20['Severity_Relevance']]
    
    bars = ax.barh(range(len(top20)), top20['Composite_Score'], color=colors, edgecolor='black')
    
    ax.set_yticks(range(len(top20)))
    ax.set_yticklabels(top20['Symbol'])
    ax.invert_yaxis()
    ax.set_xlabel('Composite Score')
    ax.set_title('Top 20 Host-Directed Therapy Targets for Severe Malaria', fontweight='bold')
    
    # Legend
    handles = [plt.Rectangle((0,0),1,1, facecolor=c, edgecolor='black') 
               for c in SEVERITY_COLORS.values()]
    ax.legend(handles, SEVERITY_COLORS.keys(), title='Severity Relevance', 
              loc='lower right', framealpha=0.9)
    
    plt.tight_layout()
    plt.savefig(BASE_DIR / 'outputs' / 'figures' / 'figure1_target_prioritization.png', 
                dpi=300, bbox_inches='tight')
    plt.close()
    print("  Saved figure1_target_prioritization.png")

def figure2_compound_distribution():
    """Compound distribution by clinical phase and target pathway."""
    print("Generating Figure 2: Compound Distribution...")
    
    df = pd.read_csv(BASE_DIR / 'outputs' / 'tables' / 'compounds_ranked.csv')
    
    fig, axes = plt.subplots(1, 2, figsize=(14, 6))
    
    # Panel A: By clinical phase
    phase_map = {4: 'FDA Approved', 3: 'Phase III', 2: 'Phase II', 1: 'Phase I'}
    df['Phase_Label'] = df['Phase'].map(phase_map)
    phase_counts = df['Phase_Label'].value_counts()
    
    colors_phase = ['#2E8B57', '#4682B4', '#DDA0DD', '#F0E68C']
    axes[0].pie(phase_counts, labels=phase_counts.index, autopct='%1.0f%%',
                colors=colors_phase, startangle=90, explode=[0.05]*len(phase_counts))
    axes[0].set_title('A. Compounds by Clinical Phase', fontweight='bold')
    
    # Panel B: Compounds per target category
    target_cats = {
        'Endothelial': ['TEK', 'ANGPT1', 'ANGPT2', 'VEGFA', 'EDN1'],
        'Cytokine': ['IL6', 'IL1B', 'TNF', 'IL10'],
        'Coagulation': ['SERPINE1', 'F3', 'PROCR', 'THBD'],
        'Neuroprotection': ['EPO', 'BDNF'],
        'Oxidative': ['HMOX1', 'NFE2L2'],
        'Complement': ['C5', 'C5AR1']
    }
    
    cat_counts = []
    for cat, genes in target_cats.items():
        count = df[df['Related_Gene'].isin(genes)].shape[0]
        cat_counts.append((cat, count))
    
    cat_df = pd.DataFrame(cat_counts, columns=['Category', 'Count'])
    colors_cat = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFEAA7', '#DDA0DD']
    axes[1].bar(cat_df['Category'], cat_df['Count'], color=colors_cat, edgecolor='black')
    axes[1].set_xlabel('Target Category')
    axes[1].set_ylabel('Number of Compounds')
    axes[1].set_title('B. Compounds by Target Category', fontweight='bold')
    axes[1].tick_params(axis='x', rotation=45)
    
    plt.tight_layout()
    plt.savefig(BASE_DIR / 'outputs' / 'figures' / 'figure2_compound_distribution.png',
                dpi=300, bbox_inches='tight')
    plt.close()
    print("  Saved figure2_compound_distribution.png")

def figure3_target_potency():
    """Maximum compound potency by target gene."""
    print("Generating Figure 3: Target Potency...")
    
    df = pd.read_csv(BASE_DIR / 'outputs' / 'tables' / 'compounds_ranked.csv')
    
    # Get max pChEMBL per gene
    potency = df.groupby('Related_Gene')['pChEMBL'].max().sort_values(ascending=False).head(15)
    
    fig, ax = plt.subplots(figsize=(12, 6))
    
    colors = plt.cm.RdYlGn(np.linspace(0.2, 0.8, len(potency)))[::-1]
    bars = ax.bar(potency.index, potency.values, color=colors, edgecolor='black')
    
    ax.axhline(y=6.0, color='red', linestyle='--', linewidth=1.5, label='1 µM threshold')
    ax.axhline(y=8.0, color='green', linestyle='--', linewidth=1.5, label='10 nM threshold')
    
    ax.set_xlabel('Target Gene')
    ax.set_ylabel('Maximum pChEMBL Value')
    ax.set_title('Compound Potency by Target Gene', fontweight='bold')
    ax.legend(loc='upper right')
    ax.tick_params(axis='x', rotation=45)
    
    plt.tight_layout()
    plt.savefig(BASE_DIR / 'outputs' / 'figures' / 'figure3_target_potency.png',
                dpi=300, bbox_inches='tight')
    plt.close()
    print("  Saved figure3_target_potency.png")

def figure4_pathway_heatmap():
    """Pathway-level target distribution and scores."""
    print("Generating Figure 4: Pathway Analysis...")
    
    df = pd.read_csv(BASE_DIR / 'outputs' / 'tables' / 'targets_ranked.csv')
    
    pathway_stats = df.groupby('Pathway').agg({
        'Composite_Score': ['count', 'mean', 'std']
    }).reset_index()
    pathway_stats.columns = ['Pathway', 'Count', 'Mean', 'SD']
    pathway_stats = pathway_stats.sort_values('Mean', ascending=False)
    
    fig, axes = plt.subplots(1, 2, figsize=(14, 6))
    
    # Panel A: Target count
    colors = plt.cm.Blues(np.linspace(0.3, 0.9, len(pathway_stats)))
    axes[0].barh(pathway_stats['Pathway'], pathway_stats['Count'], color=colors, edgecolor='black')
    axes[0].set_xlabel('Number of Targets')
    axes[0].set_title('A. Targets per Pathway', fontweight='bold')
    axes[0].invert_yaxis()
    
    # Panel B: Mean scores with error bars
    axes[1].barh(pathway_stats['Pathway'], pathway_stats['Mean'], 
                 xerr=pathway_stats['SD'].fillna(0), color=colors, edgecolor='black',
                 capsize=3)
    axes[1].set_xlabel('Mean Composite Score')
    axes[1].set_title('B. Mean Score by Pathway', fontweight='bold')
    axes[1].invert_yaxis()
    
    plt.tight_layout()
    plt.savefig(BASE_DIR / 'outputs' / 'figures' / 'figure4_pathway_heatmap.png',
                dpi=300, bbox_inches='tight')
    plt.close()
    print("  Saved figure4_pathway_heatmap.png")

def figure5_malaria_timeline():
    """Malaria severity progression and HDT intervention windows."""
    print("Generating Figure 5: Malaria Severity Timeline...")
    
    fig, ax = plt.subplots(figsize=(14, 8))
    
    # Timeline phases
    phases = [
        (0, 7, 'Incubation\n(7-14 days)', '#90EE90', 0.3),
        (7, 14, 'Uncomplicated\nMalaria', '#FFD700', 0.5),
        (14, 21, 'Severe\nMalaria', '#FF6347', 0.7),
        (21, 28, 'Cerebral\nMalaria', '#8B0000', 0.9),
        (28, 35, 'Recovery/\nSequelae', '#87CEEB', 0.4)
    ]
    
    for start, end, label, color, alpha in phases:
        ax.axvspan(start, end, alpha=alpha, color=color, label=label)
        ax.text((start+end)/2, 0.95, label, ha='center', va='top', fontsize=10,
                transform=ax.get_xaxis_transform(), fontweight='bold')
    
    # Parasitemia curve
    days = np.linspace(0, 35, 100)
    parasitemia = np.exp(-0.1*(days-14)**2) * 100
    parasitemia[days < 7] = parasitemia[days < 7] * 0.1
    ax.plot(days, parasitemia, 'k-', linewidth=3, label='Parasitemia')
    
    # Cytokine levels
    cytokines = np.exp(-0.05*(days-18)**2) * 80
    ax.plot(days, cytokines, 'r--', linewidth=2, label='Cytokine Storm')
    
    # HDT intervention windows
    ax.annotate('EPO\nWindow', xy=(18, 70), fontsize=9, ha='center',
                bbox=dict(boxstyle='round', facecolor='yellow', alpha=0.8))
    ax.annotate('Anti-IL6\nWindow', xy=(16, 60), fontsize=9, ha='center',
                bbox=dict(boxstyle='round', facecolor='orange', alpha=0.8))
    ax.annotate('Statin\nWindow', xy=(10, 40), fontsize=9, ha='center',
                bbox=dict(boxstyle='round', facecolor='lightgreen', alpha=0.8))
    
    ax.set_xlim(0, 35)
    ax.set_ylim(0, 100)
    ax.set_xlabel('Days Post-Infection', fontsize=12)
    ax.set_ylabel('Relative Level (%)', fontsize=12)
    ax.set_title('Malaria Severity Progression and HDT Intervention Windows', 
                 fontsize=14, fontweight='bold')
    
    # Legend
    ax.legend(loc='upper right', framealpha=0.9)
    
    plt.tight_layout()
    plt.savefig(BASE_DIR / 'outputs' / 'figures' / 'figure5_malaria_timeline.png',
                dpi=300, bbox_inches='tight')
    plt.close()
    print("  Saved figure5_malaria_timeline.png")

def main():
    print("="*60)
    print("GENERATING MALARIA HDT FIGURES")
    print("="*60)
    
    figure1_target_prioritization()
    figure2_compound_distribution()
    figure3_target_potency()
    figure4_pathway_heatmap()
    figure5_malaria_timeline()
    
    print("\nAll 5 figures generated successfully!")

if __name__ == '__main__':
    main()
