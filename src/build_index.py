"""Build and persist the hybrid retrieval index."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from retriever import Retriever

def main() -> None:
    r = Retriever.build()
    r.save()
    print(f"indexed {len(r.chunks)} chunks  dense={'on' if r.has_dense else 'off'}")

if __name__ == "__main__":
    main()
