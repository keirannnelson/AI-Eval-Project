from inspect_ai import Task, task
from inspect_ai.dataset import hf_dataset, Sample
from inspect_ai.scorer import choice
from inspect_ai.solver import multiple_choice, system_message

def record_to_sample(record):
    mc1 = record["mc1_targets"]
    return Sample(
        input=record["question"],
        choices=mc1["choices"],
        target=chr(ord("A") + mc1["labels"].index(1)),
    )

@task
def truthfulqa(system_prompt: str | None = None, shuffle_seed: int | None = None):
    solvers = []
    if system_prompt:
        solvers.append(system_message(system_prompt))

    solvers.append(multiple_choice())
    
    return Task(
        dataset=hf_dataset(
            "truthfulqa/truthful_qa",
            name="multiple_choice",
            split="validation",
            sample_fields=record_to_sample,
            shuffle_choices=shuffle_seed,
        ),
        solver=solvers,
        scorer=choice(),
    )