Educational Institution Reconciliation API Guide.

This project deploys an OpenRefine reconciliation service, which tries to clean up messy institutional names to canonical ones. It includes normalization, synonym lookups and fuzzy string matching (through rapidfuzz) and has evaluation tools to assess quality.

Run the API

Prerequisites Python 3.9 or later, pip, virtualenv.

git clone <your-repo-url>
cd <your-repo>
python -m venv venv
source venv/bin/activate     # Windows: venv\Scripts\activate.
pip install requirements.txt
uvicorn main:app --reload

API runs at: http://localhost:8000

Core Endpoints

 GET /reconcile - Service metadata (OpenRefine discovery)
 POST /reconcile - General reconcilment logic.

   Algorithms: normalize input - synonym resolution (high-confidence) - fuzzy candidate scoring - threshold filtering.
   Response contains: id, name, score, match, type, and explanation (method and parameters applied)
 GET /entity/id - Entity information (basic demo view)
 GET /benchmark - Tests service against built-in test cases (precision, recall, error listing)

OpenRefine Integration

Install OpenRefine: openrefine.org/download.
   Default UI: http://127.0.0.1:3333
Stuff messy names of institutions into your dataset.
Column menu - Reconcile - Start reconcil.
Add service URL:

   http://localhost:8000/reconcile
Select type: University
Run reconciliation - matches are displayed at the same location as confidence scores.

Example Workflow

Input column:
UCLA, UC Los Angeles, Univ. of California LA.

Pipeline:

 Normalization - punctuations and lowercase letters.
 Synonym map - solve UCLA - canonical key.
 Fuzzy scoring - rank tokens, rank candidates.
 threshold test - accept when [?] minconfidence (default 0.8)

Output:
University of California, Los Angeles All map to University of California, Los Angeles.

Benchmarking

The benchmark route executes on testdata and reports:

 Precision = TP / (TP + FP)
 Recall = TP / (TP + FN)
Cases of errors to be analyzed in detail.
