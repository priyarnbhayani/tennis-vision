# Tennis stroke classification

Compare a baseline trained from scratch with a fine-tuned model for classifying tennis strokes. Inspect the evaluation notebook for the comparison procedure.

Use a separate Python environment and install dependencies with `python -m pip install -r requirements.txt`.

## Notebook guide

Open these files in Jupyter. Saved cell outputs and execution metadata have been cleared. Review data paths, model downloads and API calls before running.

- [00_sanity_check_data](notebooks/00_sanity_check_data.ipynb)
- [01_baseline_from_scratch](notebooks/01_baseline_from_scratch.ipynb)
- [02_finetune_pretrained](notebooks/02_finetune_pretrained.ipynb)
- [03_evaluation_and_figures](notebooks/03_evaluation_and_figures.ipynb)

This source selection excludes the original data, credentials and model weights. Some experiments require additional local inputs.

## Running the notebooks

Run the data check from the project root and inspect `splits.csv` before training. Run the baseline and fine-tuning notebooks with the same split. The evaluation notebook expects `baseline_best.pt` and `finetune_r3d18_best.pt`. Keep clips from one source recording in a single split and inspect the confusion matrix for strokes that the models repeatedly confuse.

Use a separate environment for this project. Install the main packages with `python -m pip install jupyterlab -r requirements.txt`. Run `python check_example.py` to check `uniform_sample_indices` on small inputs without loading a model or reading the study data. Open the notebooks with `jupyter lab`. Check any installation cells against your hardware before running them.
