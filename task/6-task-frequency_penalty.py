from task.app.main import run

run(
    deployment_name='gpt-4o',
    print_only_content=True,
    frequency_penalty=2.0,  # Strong penalty, less repetition
)

run(
    deployment_name='gpt-4o',
    print_only_content=True,
    frequency_penalty=-2.0,  # Encourages repetition, may produce odd results
)

run(
    deployment_name='gpt-4o',
    print_only_content=True,
    frequency_penalty=0.0,  # Default
)

run(
    deployment_name='gpt-4o',
    print_only_content=True,
    frequency_penalty=1.0,  # Moderate penalty
)