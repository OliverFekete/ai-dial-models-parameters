from task.app.main import run

run(
    deployment_name='gpt-4o',
    seed=42,      # Makes the output deterministic
    n=5,          # Requests 5 choices
    print_only_content=True,
)