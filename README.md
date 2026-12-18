# AWS-Bedrock-practice

- WIP (I am just playing.)
- S3 bucket (web_and_results) storing index.html and saving search results under results/.
- CloudFront distribution with Origin Access Control (OAC) serving index.html over HTTPS (https://...) without making the S3 bucket public.
- API Gateway (HTTP API) exposing POST /search and forwarding requests to Lambda.
- AWS Lambda function (Python) that invokes Amazon Bedrock, writes the result to S3, and returns the response to the browser.
- Amazon Bedrock the model family is Meta Llama (for example, meta.llama3-3-70b-instruct-v1:0 or newer Llama 4 models, with many older Llama 3.x variants now legacy or end-of-life).
