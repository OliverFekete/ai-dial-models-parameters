from task.app.main import run

run(
    deployment_name='gpt-4o',
    print_only_content=True,
    presence_penalty=2.0,  # Strong penalty, encourages new topics
)

run(
    deployment_name='gpt-4o',
    print_only_content=True,
    presence_penalty=-2.0,  # Negative penalty, more likely to repeat topics
)

run(
    deployment_name='gpt-4o',
    print_only_content=True,
    presence_penalty=0.0,  # Default
)

run(
    deployment_name='gpt-4o',
    print_only_content=True,
    presence_penalty=1.0,  # Moderate penalty
)