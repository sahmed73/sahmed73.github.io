from rdkit import Chem
from unittest.mock import patch

from app import app


client = app.test_client()
origin = {"Origin": "https://sahmed73.github.io"}

response = client.post("/api/smiles-3d", json={"smiles": "CCO"}, headers=origin)
assert response.status_code == 200
assert response.headers["Access-Control-Allow-Origin"] == origin["Origin"]
mol = Chem.MolFromMolBlock(response.json["sdf"], removeHs=False)
assert mol is not None and mol.GetNumAtoms() == 9 and mol.GetConformer().Is3D()
assert "MMFF94" in response.json["method"]

for field, expected in (("auto", "MMFF94"), ("mmff94", "MMFF94"), ("mmff94s", "MMFF94s"), ("uff", "UFF"), ("none", "no force-field optimization")):
    response = client.post("/api/smiles-3d", json={"smiles": "CCO", "force_field": field})
    assert response.status_code == 200, response.json
    assert expected in response.json["method"]
    assert Chem.MolFromMolBlock(response.json["sdf"], removeHs=False).GetConformer().Is3D()

with patch("app.AllChem.MMFFOptimizeMolecule", side_effect=AssertionError("unexpected optimization")), patch("app.AllChem.UFFOptimizeMolecule", side_effect=AssertionError("unexpected optimization")):
    assert client.post("/api/smiles-3d", json={"smiles": "CCO", "force_field": "none"}).status_code == 200
assert client.post("/api/smiles-3d", json={"smiles": "[B]", "force_field": "mmff94"}).status_code == 422
assert client.post("/api/smiles-3d", json={"smiles": "[Zn+2]", "force_field": "uff"}).status_code == 422
assert client.post("/api/smiles-3d", json={"smiles": "CCO", "force_field": "unknown"}).status_code == 422
assert "none" in client.get("/health").json["force_fields"]

assert client.options("/api/smiles-3d", headers=origin).status_code == 204
assert client.post("/api/smiles-3d", json={"smiles": "not a smiles"}).status_code == 422
assert client.post("/api/smiles-3d", json={"smiles": "C" * 100}).status_code == 422
assert client.post("/api/smiles-3d", json={"smiles": "C" * 501}).status_code == 422
assert client.post("/api/smiles-3d", data="x" * 2049, content_type="application/json").status_code == 413
assert "Access-Control-Allow-Origin" not in client.post("/api/smiles-3d", json={"smiles": "CCO"}, headers={"Origin": "https://example.com"}).headers
response = client.post("/api/smiles-2d", json={"smiles": "c1ccccc1O"}, headers=origin)
assert response.status_code == 200, response.json
assert response.headers["Access-Control-Allow-Origin"] == origin["Origin"]
assert response.json["svg"].lstrip().startswith("<svg") and "<script" not in response.json["svg"]
assert response.json["formula"] == "C6H6O"
assert not Chem.MolFromMolBlock(response.json["molblock"]).GetConformer().Is3D()
assert client.post("/api/smiles-2d", json={"smiles": "not a smiles"}).status_code == 422
assert client.post("/api/smiles-2d", json={"smiles": ""}).status_code == 422
assert client.post("/api/smiles-2d", data="CCO", content_type="text/plain").status_code == 415
assert client.options("/api/smiles-2d", headers=origin).status_code == 204
assert client.get("/health", headers=origin).headers["Access-Control-Allow-Origin"] == origin["Origin"]
print("RDKit API checks passed")
