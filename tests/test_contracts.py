import pytest
from nba_intelligence.core.contracts import DatasetContract

def test_private_data_cannot_be_published():
    with pytest.raises(PermissionError):
        DatasetContract("u1", "authorized_internal", "1").assert_public_safe()

def test_synthetic_data_can_be_published():
    DatasetContract("demo", "synthetic", "1").assert_public_safe()
