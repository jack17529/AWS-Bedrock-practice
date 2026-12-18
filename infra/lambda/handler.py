import json
import os
import uuid
from datetime import datetime, timezone

import boto3

bedrock = boto3.client("bedrock-runtime")
s3 = boto3.client("s3")

MODEL_ID = os.environ["MODEL_ID"]
BUCKET = os.environ["RESULTS_BUCKET"]


def _resp(status, body):
    return {
        "statusCode": status,
        "headers": {"Content-Type": "application/json"},
        "body": json.dumps(body),
    }


def lambda_handler(event, context):
    try:
        body = json.loads(event.get("body") or "{}")
    except json.JSONDecodeError:
        return _resp(400, {"error": "invalid JSON"})

    query = (body.get("query") or "").strip()
    if not query or len(query) > 2000:
        return _resp(400, {"error": "query must be 1-2000 characters"})

    try:
        out = bedrock.converse(
            modelId=MODEL_ID,
            messages=[{"role": "user", "content": [{"text": query}]}],
            inferenceConfig={"maxTokens": 512, "temperature": 0.5},
        )
        answer = out["output"]["message"]["content"][0]["text"]
    except Exception as e:  # keep it rough; narrow this in real code
        print(f"bedrock error: {e}")
        return _resp(502, {"error": "model call failed"})

    now = datetime.now(timezone.utc)
    key = f"results/{now:%Y/%m/%d}/{uuid.uuid4()}.json"
    s3.put_object(
        Bucket=BUCKET,
        Key=key,
        Body=json.dumps(
            {"timestamp": now.isoformat(), "model": MODEL_ID, "query": query, "answer": answer}
        ).encode(),
        ContentType="application/json",
    )

    return _resp(200, {"answer": answer, "stored_as": key})