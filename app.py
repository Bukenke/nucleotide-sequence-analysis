from flask import Flask, jsonify, render_template, request

app = Flask(__name__)

DNA_BASES = set("ATGC")
RNA_BASES = set("AUGC")
DNA_COMPLEMENT = str.maketrans("ATGC", "TACG")
RNA_TO_DNA = str.maketrans("U", "T")
CODON_TABLE = {
    "TTT": "F",
    "TTC": "F",
    "TTA": "L",
    "TTG": "L",
    "CTT": "L",
    "CTC": "L",
    "CTA": "L",
    "CTG": "L",
    "ATT": "I",
    "ATC": "I",
    "ATA": "I",
    "ATG": "M",
    "GTT": "V",
    "GTC": "V",
    "GTA": "V",
    "GTG": "V",
    "TCT": "S",
    "TCC": "S",
    "TCA": "S",
    "TCG": "S",
    "CCT": "P",
    "CCC": "P",
    "CCA": "P",
    "CCG": "P",
    "ACT": "T",
    "ACC": "T",
    "ACA": "T",
    "ACG": "T",
    "GCT": "A",
    "GCC": "A",
    "GCA": "A",
    "GCG": "A",
    "TAT": "Y",
    "TAC": "Y",
    "TAA": "*",
    "TAG": "*",
    "CAT": "H",
    "CAC": "H",
    "CAA": "Q",
    "CAG": "Q",
    "AAT": "N",
    "AAC": "N",
    "AAA": "K",
    "AAG": "K",
    "GAT": "D",
    "GAC": "D",
    "GAA": "E",
    "GAG": "E",
    "TGT": "C",
    "TGC": "C",
    "TGA": "*",
    "TGG": "W",
    "CGT": "R",
    "CGC": "R",
    "CGA": "R",
    "CGG": "R",
    "AGT": "S",
    "AGC": "S",
    "AGA": "R",
    "AGG": "R",
    "GGT": "G",
    "GGC": "G",
    "GGA": "G",
    "GGG": "G",
}


def clean_sequence(raw_sequence):
    return "".join(raw_sequence.split()).upper()


def translate_dna(sequence):
    protein = []
    for i in range(0, len(sequence) - 2, 3):
        codon = sequence[i : i + 3]
        protein.append(CODON_TABLE.get(codon, "X"))
    return "".join(protein)


@app.get("/")
def index():
    return render_template("index.html")


@app.post("/analyze")
def analyze():
    data = request.get_json(silent=True) or {}
    raw_sequence = str(data.get("sequence", ""))
    seq_type = str(data.get("seq_type", "DNA")).upper()
    sequence = clean_sequence(raw_sequence)

    if not sequence:
        return jsonify({"error": "Please provide a sequence."}), 400

    if seq_type not in {"DNA", "RNA"}:
        return jsonify({"error": "Sequence type must be DNA or RNA."}), 400

    valid_bases = DNA_BASES if seq_type == "DNA" else RNA_BASES
    invalid_chars = sorted(set(sequence) - valid_bases)
    if invalid_chars:
        return jsonify(
            {
                "error": (
                    "Invalid characters detected: "
                    + ", ".join(invalid_chars)
                    + f" (expected only {'A,T,G,C' if seq_type == 'DNA' else 'A,U,G,C'})"
                )
            }
        ), 400

    length = len(sequence)
    a_count = sequence.count("A")
    c_count = sequence.count("C")
    g_count = sequence.count("G")
    t_or_u = "T" if seq_type == "DNA" else "U"
    t_or_u_count = sequence.count(t_or_u)
    gc_percent = ((g_count + c_count) / length) * 100

    if seq_type == "DNA":
        reverse_complement = sequence.translate(DNA_COMPLEMENT)[::-1]
        rna_transcript = sequence.replace("T", "U")
        coding_dna = sequence
    else:
        dna_equivalent = sequence.translate(RNA_TO_DNA)
        reverse_complement = dna_equivalent.translate(DNA_COMPLEMENT)[::-1].replace("T", "U")
        rna_transcript = sequence
        coding_dna = dna_equivalent

    protein = translate_dna(coding_dna)

    return jsonify(
        {
            "length": length,
            "gc_percent": round(gc_percent, 2),
            "counts": {"A": a_count, t_or_u: t_or_u_count, "G": g_count, "C": c_count},
            "reverse_complement": reverse_complement,
            "rna_transcript": rna_transcript,
            "protein_preview": protein if protein else "(not enough bases for a codon)",
            "sequence_type": seq_type,
        }
    )


if __name__ == "__main__":
    app.run(debug=True)
