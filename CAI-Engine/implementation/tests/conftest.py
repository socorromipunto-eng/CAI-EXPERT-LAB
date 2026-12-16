import pytest

from tests.approval_fixtures import LabSigner


@pytest.fixture
def signed_engine(tmp_path):
    signer = LabSigner(tmp_path)
    return signer.engine(tmp_path / "rt"), signer
