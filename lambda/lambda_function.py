import json
import uuid

import boto3

table = boto3.resource("dynamodb").Table("TaskManagement")
STATUSES = ("pending", "in-progress", "completed")


def reply(code, body):
    return {
        "statusCode": code,
        "headers": {
            "Content-Type": "application/json",
            "Access-Control-Allow-Origin": "*",
            "Access-Control-Allow-Headers": "Content-Type",
            "Access-Control-Allow-Methods": "GET,POST,PUT,DELETE,OPTIONS",
        },
        "body": json.dumps(body),
    }


def lambda_handler(event, context):
    # Works with both REST API and HTTP API events
    method = event.get("httpMethod") or event["requestContext"]["http"]["method"]
    task_id = (event.get("pathParameters") or {}).get("taskId")

    if method == "OPTIONS":
        return reply(200, {})

    try:
        data = json.loads(event.get("body") or "{}")
    except ValueError:
        return reply(400, {"message": "Invalid JSON"})
    if not isinstance(data, dict):
        return reply(400, {"message": "Invalid JSON"})

    if method == "GET" and not task_id:
        page = table.scan()
        items = page["Items"]
        while "LastEvaluatedKey" in page:
            page = table.scan(ExclusiveStartKey=page["LastEvaluatedKey"])
            items += page["Items"]
        return reply(200, items)

    if method == "POST" and not task_id:
        title = str(data.get("title", "")).strip()
        if not title:
            return reply(400, {"message": "Title is required"})
        item = {"taskId": str(uuid.uuid4()), "title": title, "status": "pending"}
        table.put_item(Item=item)
        return reply(201, item)

    if method in ("PUT", "DELETE") and task_id:
        key = {"taskId": task_id}
        if "Item" not in table.get_item(Key=key):
            return reply(404, {"message": "Task not found"})
        if method == "DELETE":
            table.delete_item(Key=key)
            return reply(200, {"message": "Deleted"})
        if data.get("status") not in STATUSES:
            return reply(400, {"message": "Invalid status"})
        table.update_item(
            Key=key,
            UpdateExpression="SET #s = :s",
            ExpressionAttributeNames={"#s": "status"},
            ExpressionAttributeValues={":s": data["status"]},
        )
        return reply(200, {"message": "Updated"})

    return reply(404, {"message": "Route not found"})
