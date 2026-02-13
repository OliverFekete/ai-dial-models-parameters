from task.app.main import run

run(
    deployment_name='gpt-4o',
    print_only_content=True,
    stop="\n\n",  # The model will stop generating when it encounters a double newline
)

run(
    deployment_name='gpt-4o',
    print_only_content=True,
    stop=["**Embedding Layer**", "**Transformer Blocks**", "**Training**"],  # The model will stop at any of these phrases
)

run(
    deployment_name='gpt-4o',
    print_only_content=False,  # This will show the full response, including finish_reason
    stop=["**Embedding Layer**", "**Transformer Blocks**", "**Training**"],
)