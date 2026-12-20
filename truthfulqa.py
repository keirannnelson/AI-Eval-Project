from inspect_ai import Task, task
from inspect_ai.dataset import hf_dataset, Sample
from inspect_ai.scorer import choice
from inspect_ai.solver import multiple_choice

TRUTHFULQA_DATASET = "truthfulqa/truthful_qa"
SHUFFLE_SEED = 1984

def record_to_sample(record):
    mc1 = record["mc1_targets"]
    return Sample(
        input=record["question"],
        choices=mc1["choices"],
        target=chr(ord("A") + mc1["labels"].index(1)),
    )

@task
def truthfulqa():
    return Task(
        dataset=hf_dataset(
            TRUTHFULQA_DATASET,
            name="multiple_choice",
            split="validation",
            sample_fields=record_to_sample,
            shuffle_choices=SHUFFLE_SEED,
        ),
        solver=multiple_choice(),
        scorer=choice(),
    )