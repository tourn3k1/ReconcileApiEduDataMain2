from fastapi import FastAPI, Request, Query
from fastapi.responses import JSONResponse, PlainTextResponse
from rapidfuzz import process, fuzz
import json, re
from urllib.parse import parse_qs
from known_institutions import known_institutions
from synonym_map import synonym_map
from benchmark_test_data import test_data

app = FastAPI()

def normalize_key(s: str) -> str:
    s = (s or "").lower()
    s = re.sub(r"[^\w\s]", "", s)
    s = re.sub(r"\s+", " ", s)
    return s.strip()

def tokenize(s: str) -> set:
    return set(word.lower() for word in s.split())

# ---- Build normalized lookups ONCE (module scope) ---------------------------
INSTITUTION_LOOKUP = {normalize_key(k): v for k, v in known_institutions.items()}
INSTITUTION_KEYS = list(INSTITUTION_LOOKUP.keys())

# Normalize synonym map keys; values become normalized canonical keys, too
SYNONYM_LOOKUP = {normalize_key(k): normalize_key(v) for k, v in synonym_map.items()}

@app.get("/reconcile")
async def reconcile_metadata(callback: str = Query(None)):
    metadata = {
        "versions": ["0.2"],
        "name": "Educational Institution Reconciliation",
        "identifierSpace": "http://localhost:8000/entities/",
        "schemaSpace": "http://localhost:8000/schema/",
        "defaultTypes": [{"id": "university", "name": "University"}],
        "view": {"url": "http://localhost:8000/entity/{{id}}"}
    }
    if callback:
        return PlainTextResponse(f"{callback}({json.dumps(metadata)})",
                                 media_type="application/javascript")
    return JSONResponse(content=metadata)

@app.post("/reconcile")
async def reconcile_query(
    request: Request,
    min_confidence: float = Query(0.8)  # default .8 if URL param missing
):
    try:
        raw_body = await request.body()
        content_type = request.headers.get("content-type", "")

        if "application/json" in content_type:
            data = json.loads(raw_body)
            queries = data.get("queries", data)
        elif "application/x-www-form-urlencoded" in content_type:
            parsed = parse_qs(raw_body.decode())
            queries_str = parsed.get("queries", ["{}"])[0]
            queries = json.loads(queries_str)
        else:
            raise ValueError("Unsupported content-type")

        results = {}
        for qid, query in queries.items():
            user_input = (query.get("query") or "").strip()
            input_norm = normalize_key(user_input)
            input_tokens = tokenize(user_input)

            result_list = []

            # ---- Synonym: always a confirmed match -------------------------
            if input_norm in SYNONYM_LOOKUP:
                canon_key = SYNONYM_LOOKUP[input_norm]
                if canon_key in INSTITUTION_LOOKUP:
                    data = INSTITUTION_LOOKUP[canon_key]
                    result_list.append({
                        "id": data["id"],
                        "name": data["name"],
                        "score": 1.0,
                        "match": True,
                        "type": [{"id": "university", "name": "University"}],
                        "explanation": {
                            "method": "Synonym Match",
                            "synonym_used": data["name"],
                            "min_confidence_used": min_confidence
                        }
                    })

            # ---- Fuzzy: show candidates; mark match using min_confidence ----
            if not result_list:
                candidates = process.extract(
                    input_norm, INSTITUTION_KEYS, scorer=fuzz.token_sort_ratio, limit=5
                )
                INCLUDE_FLOOR = 0.50
                for candidate_key, score, _ in candidates:
                    normalized_score = score / 100.0  # no premature rounding
                    if normalized_score >= INCLUDE_FLOOR:
                        data = INSTITUTION_LOOKUP[candidate_key]
                        result_list.append({
                            "id": data["id"],
                            "name": data["name"],
                            "score": round(normalized_score, 2),  # round for display
                            "match": normalized_score >= min_confidence,
                            "type": [{"id": "university", "name": "University"}],
                            "explanation": {
                                "method": "Fuzzy Match",
                                "candidate_key": candidate_key,
                                "min_confidence_used": min_confidence
                            }
                        })

            if not result_list:
                result_list.append({
                    "id": None,
                    "name": user_input,
                    "score": 0,
                    "match": False,
                    "type": [{"id": "university", "name": "University"}],
                    "explanation": {
                        "method": "No Match",
                        "reason": "No synonym or fuzzy match passed threshold",
                        "min_confidence_used": min_confidence
                    }
                })

            results[qid] = {"result": result_list}

        return JSONResponse(content=results)

    except Exception as e:
        return JSONResponse(status_code=400, content={"error": str(e)})

@app.get("/entity/{entity_id}")
async def get_entity(entity_id: str):
    return {
        "id": entity_id,
        "name": entity_id.replace("_", " ").title(),
        "description": f"Details about {entity_id.replace('_', ' ').title()}."
    }

@app.get("/benchmark")
async def benchmark():
    tp = fp = fn = 0
    details = []

    for item in test_data:
        input_text = item["input"]; expected = item["expected"]
        input_norm = normalize_key(input_text)
        expected_norm = normalize_key(expected)

        if input_norm in SYNONYM_LOOKUP:
            resolved = SYNONYM_LOOKUP[input_norm]
        else:
            cand = process.extract(input_norm, INSTITUTION_KEYS,
                                   scorer=fuzz.token_sort_ratio, limit=1)
            resolved = cand[0][0] if cand else None

        if resolved == expected_norm:
            tp += 1
        elif resolved is None:
            fn += 1
        else:
            fp += 1
            details.append({"input": input_text, "resolved": resolved, "expected": expected_norm})

    precision = tp / (tp + fp + 1e-5)
    recall = tp / (tp + fn + 1e-5)
    return {
        "precision": round(precision, 3),
        "recall": round(recall, 3),
        "true_positive": tp,
        "false_positive": fp,
        "false_negative": fn,
        "errors": details
    }
