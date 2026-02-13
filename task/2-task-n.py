from task.app.main import run

run(
    deployment_name='gpt-4o',
    n=3,  # This will request 3 completion choices from the model
    print_request=False,
    print_only_content=False,
)