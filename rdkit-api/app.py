"""RDKit endpoints for the molecule viewer: 3D conformers and 2D structure drawings."""

from flask import Flask, jsonify, request
from rdkit import Chem
from rdkit.Chem import AllChem, rdDepictor, rdMolDescriptors
from rdkit.Chem.Draw import rdMolDraw2D


app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 2048
ORIGINS = {"https://sahmed73.github.io", "https://shihabahmed.com", "http://127.0.0.1:8766"}
FORCE_FIELDS = ("auto", "mmff94", "mmff94s", "uff", "none")
rdDepictor.SetPreferCoordGen(True)


@app.after_request
def allow_viewer(response):
    origin = request.headers.get("Origin")
    if origin in ORIGINS:
        response.headers["Access-Control-Allow-Origin"] = origin
        response.headers["Access-Control-Allow-Methods"] = "GET, POST, OPTIONS"
        response.headers["Access-Control-Allow-Headers"] = "Content-Type"
        response.headers["Vary"] = "Origin"
    response.headers["Cache-Control"] = "no-store"
    return response


@app.get("/health")
def health():
    return jsonify(ok=True, force_fields=FORCE_FIELDS)


@app.route("/api/smiles-3d", methods=["POST", "OPTIONS"])
def smiles_to_3d():
    if request.method == "OPTIONS":
        return "", 204
    if not request.is_json:
        return jsonify(error="Send JSON with a SMILES string."), 415
    body = request.get_json(silent=True)
    smiles = body.get("smiles") if isinstance(body, dict) else None
    force_field = body.get("force_field", "auto") if isinstance(body, dict) else None
    if not isinstance(smiles, str) or not 0 < len(smiles) <= 500:
        return jsonify(error="Enter a SMILES string of 1–500 characters."), 422
    if not isinstance(force_field, str) or force_field not in FORCE_FIELDS:
        return jsonify(error="Choose a supported force field."), 422

    mol = Chem.MolFromSmiles(smiles)
    if mol is None:
        return jsonify(error="RDKit could not parse this SMILES."), 422
    mol = Chem.AddHs(mol)
    if mol.GetNumAtoms() > 150:
        return jsonify(error="RDKit supports up to 150 atoms per SMILES here."), 422

    mmff = force_field in ("auto", "mmff94", "mmff94s") and AllChem.MMFFHasAllMoleculeParams(mol)
    uff = force_field == "uff" or (force_field == "auto" and not mmff)
    uff = uff and AllChem.UFFHasAllMoleculeParams(mol)
    if force_field in ("mmff94", "mmff94s") and not mmff:
        return jsonify(error="MMFF94 parameters are not available for all atoms in this molecule. Try UFF or no optimization."), 422
    if force_field == "uff" and not uff:
        return jsonify(error="UFF parameters are not available for all atoms in this molecule. Try MMFF94 or no optimization."), 422

    params = AllChem.ETKDGv3()
    params.randomSeed = 61453
    params.maxIterations = 200
    if AllChem.EmbedMolecule(mol, params) != 0:
        return jsonify(error="RDKit could not generate a 3D conformer."), 422

    method = "ETKDGv3"
    selected = ("mmff94" if mmff else "uff" if uff else "none") if force_field == "auto" else force_field
    if selected in ("mmff94", "mmff94s"):
        variant = "MMFF94s" if selected == "mmff94s" else "MMFF94"
        status = AllChem.MMFFOptimizeMolecule(mol, mmffVariant=variant, maxIters=500)
        if status < 0:
            return jsonify(error=f"{variant} optimization failed."), 422
        method += " + " + variant + (" (iteration limit)" if status else "")
    elif selected == "uff":
        status = AllChem.UFFOptimizeMolecule(mol, maxIters=500)
        if status < 0:
            return jsonify(error="UFF optimization failed."), 422
        method += " + UFF" + (" (iteration limit)" if status else "")
    else:
        method += " (no force-field optimization)"
    return jsonify(sdf=Chem.MolToMolBlock(mol) + "\n$$$$\n", method=method)


@app.route("/api/smiles-2d", methods=["POST", "OPTIONS"])
def smiles_to_2d():
    """Return an RDKit 2D structure drawing (SVG) and its 2D coordinates (MOL block)."""
    if request.method == "OPTIONS":
        return "", 204
    if not request.is_json:
        return jsonify(error="Send JSON with a SMILES string."), 415
    body = request.get_json(silent=True)
    smiles = body.get("smiles") if isinstance(body, dict) else None
    if not isinstance(smiles, str) or not 0 < len(smiles) <= 500:
        return jsonify(error="Enter a SMILES string of 1–500 characters."), 422
    mol = Chem.MolFromSmiles(smiles)
    if mol is None:
        return jsonify(error="RDKit could not parse this SMILES."), 422
    if mol.GetNumAtoms() > 150:
        return jsonify(error="RDKit supports up to 150 heavy atoms per SMILES here."), 422
    rdDepictor.Compute2DCoords(mol)
    drawer = rdMolDraw2D.MolDraw2DSVG(800, 600)
    options = drawer.drawOptions()
    options.clearBackground = False
    options.addStereoAnnotation = True
    options.bondLineWidth = 2
    options.padding = 0.08
    rdMolDraw2D.PrepareAndDrawMolecule(drawer, mol)
    drawer.FinishDrawing()
    svg = drawer.GetDrawingText().replace("<?xml version='1.0' encoding='iso-8859-1'?>\n", "")
    return jsonify(svg=svg, molblock=Chem.MolToMolBlock(mol), width=800, height=600,
                   formula=rdMolDescriptors.CalcMolFormula(mol))
