"""
Unit Tests for Malaria HDT Pipeline
"""

import pytest
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).parent.parent

class TestGeneSignature:
    """Test gene signature data."""
    
    def test_signature_exists(self):
        """Gene signature file exists."""
        assert (BASE_DIR / 'data' / 'gene_signature.csv').exists()
    
    def test_signature_size(self):
        """Gene signature has 50 genes."""
        df = pd.read_csv(BASE_DIR / 'data' / 'gene_signature.csv')
        assert len(df) == 50, f"Expected 50 genes, got {len(df)}"
    
    def test_required_columns(self):
        """Gene signature has required columns."""
        df = pd.read_csv(BASE_DIR / 'data' / 'gene_signature.csv')
        required = ['Gene', 'Symbol', 'Pathway', 'Severity_Relevance', 'Druggability']
        for col in required:
            assert col in df.columns, f"Missing column: {col}"
    
    def test_unique_symbols(self):
        """Gene symbols are unique."""
        df = pd.read_csv(BASE_DIR / 'data' / 'gene_signature.csv')
        assert df['Symbol'].nunique() == len(df), "Duplicate gene symbols found"
    
    def test_valid_pathways(self):
        """All pathways are valid."""
        df = pd.read_csv(BASE_DIR / 'data' / 'gene_signature.csv')
        valid_pathways = {'endothelial', 'cytokine', 'coagulation', 'adhesion', 
                         'oxidative', 'neuroprotection', 'complement'}
        for pathway in df['Pathway'].unique():
            assert pathway in valid_pathways, f"Invalid pathway: {pathway}"
    
    def test_valid_severity(self):
        """All severity values are valid."""
        df = pd.read_csv(BASE_DIR / 'data' / 'gene_signature.csv')
        valid_severity = {'Cerebral', 'Severe', 'Protective', 'Both'}
        for sev in df['Severity_Relevance'].unique():
            assert sev in valid_severity, f"Invalid severity: {sev}"


class TestPipelineOutputs:
    """Test pipeline outputs."""
    
    def test_targets_file_exists(self):
        """Targets ranked file exists after pipeline run."""
        # This test requires pipeline to be run first
        path = BASE_DIR / 'outputs' / 'tables' / 'targets_ranked.csv'
        if path.exists():
            df = pd.read_csv(path)
            assert len(df) == 50
            assert 'Rank' in df.columns
            assert 'Composite_Score' in df.columns
    
    def test_compounds_file_exists(self):
        """Compounds ranked file exists after pipeline run."""
        path = BASE_DIR / 'outputs' / 'tables' / 'compounds_ranked.csv'
        if path.exists():
            df = pd.read_csv(path)
            assert len(df) >= 25
            assert 'Drug' in df.columns
            assert 'pChEMBL' in df.columns


class TestConfiguration:
    """Test configuration file."""
    
    def test_config_exists(self):
        """Config file exists."""
        assert (BASE_DIR / 'config' / 'malaria_config.yaml').exists()
    
    def test_config_valid_yaml(self):
        """Config is valid YAML."""
        import yaml
        with open(BASE_DIR / 'config' / 'malaria_config.yaml') as f:
            config = yaml.safe_load(f)
        assert 'project' in config
        assert 'disease' in config
        assert 'pathways' in config


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
