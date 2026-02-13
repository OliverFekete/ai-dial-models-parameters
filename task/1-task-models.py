from task.app.main import run

# Try with gpt-4o
run(
    deployment_name='gpt-4o',
    print_request=False,
    print_only_content=False,
)

# Try with claude-3-7-sonnet@20250219
run(
    deployment_name='claude-3-7-sonnet@20250219',
    print_request=False,
    print_only_content=False,
)

# Try with gemini-2.5-pro
run(
    deployment_name='gemini-2.5-pro',
    print_request=False,
    print_only_content=False,
)