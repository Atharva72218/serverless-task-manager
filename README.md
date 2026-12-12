# Serverless Task Manager

A web app to add, view, update and delete tasks.

## Files
- `index.html`: frontend
- `lambda/lambda_function.py`: backend Lambda code (Python)
- `lambda-policy.json`: DynamoDB permissions for the Lambda role

## API
- `GET /tasks`: list tasks
- `POST /tasks`: add a task
- `PUT /tasks/{taskId}`: update status
- `DELETE /tasks/{taskId}`: delete a task

## Setup
1. Create a DynamoDB table named `TaskManagement` with partition key `taskId` (String).
2. Deploy the Lambda code and attach the policy, replacing `YOUR_ACCOUNT_ID`.
3. Connect the API Gateway routes to the Lambda function and enable CORS.
4. Open `index.html` and enter your API invoke URL.

## Screenshots
![API Gateway](screenshots/api-gateway.png)
![Lambda permissions](screenshots/lambda-permissions.png)

## Screenshots
![API Gateway](screenshots/api-gateway.png)
![Lambda permissions](screenshots/lambda-permissions.png)
