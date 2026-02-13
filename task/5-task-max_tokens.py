from task.app.main import run

run(
    deployment_name='gpt-4o',
    max_tokens=10,  # Limits the response to 10 tokens
    print_only_content=False,  # Set to False to see the full response object, including finish_reason
)