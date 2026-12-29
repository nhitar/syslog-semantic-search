import json
import sys
import ollama
import numpy
from collections import defaultdict
from pathlib import Path
from drain3 import TemplateMiner
from drain3.template_miner_config import TemplateMinerConfig

TEMPLATES_PATH = Path("templates")
EMBEDDINGS_PATH = Path("embeddings")
MATRIX_PATH = Path("cosine_matrix")


def read_input():
    log_file = sys.argv[1] if len(sys.argv) > 1 else "app.log"
    path = Path(log_file)
    if not path.exists():
        print(f"Файл не найден: {path}")
        sys.exit(1)
    return path


def find_templates(path):
    lines = [ln.strip() for ln in path.read_text(encoding="utf-8", errors="ignore").splitlines() if ln.strip()]

    cfg = TemplateMinerConfig()
    cfg.config_file = None
    miner = TemplateMiner(config=cfg)

    counts = defaultdict(int)
    templates = {}
    total = 0

    for raw in lines:
        result = miner.add_log_message(raw)
        cid = result["cluster_id"]
        counts[cid] += 1
        templates[cid] = result["template_mined"]
        total += 1

    items = sorted(((cnt, templates[cid]) for cid, cnt in counts.items()), key=lambda x: (-x[0], x[1]))

    with TEMPLATES_PATH.open("w", encoding="utf-8") as file:
        file.write(f"{'Покрытие'} {'Шаблон'}\n")
        file.write("-" * 60 + "\n")
        for cnt, tmpl in items:
            cov = (cnt / total * 100.0) if total else 0.0
            file.write(f"{cov:.2f}%   {tmpl}\n")


def create_embeddings():
    lines = [ln.strip() for ln in TEMPLATES_PATH.read_text(encoding="utf-8", errors="ignore").splitlines() if ln.strip()]
    with EMBEDDINGS_PATH.open("w", encoding="utf-8") as file:
        for line in lines[2:]:
            template = line.split("%", 1)[1].lstrip()
            response = ollama.embed(
                model='all-minilm',
                input=template,
            )
            emb = response.embeddings[0]
            file.write(json.dumps(emb) + "\n")


def find_closest():
    lines = [ln.strip() for ln in EMBEDDINGS_PATH.read_text(encoding="utf-8", errors="ignore").splitlines() if ln.strip()]
    embeddings = numpy.array([json.loads(line) for line in lines], dtype=numpy.float64)
    norms = numpy.linalg.norm(embeddings, axis=1, keepdims=True)
    normalized = embeddings / norms
    numpy.savetxt(MATRIX_PATH, normalized @ normalized.T, fmt="%.8f", delimiter=",")


def main():
    path = read_input()
    find_templates(path)
    create_embeddings()
    find_closest()


if __name__ == "__main__":
    main()
