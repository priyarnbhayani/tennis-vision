# Tennis stroke classification

I compared a model trained from scratch with a fine-tuned video model. I sampled frames across each stroke to include the preparation and follow-through. On very short clips, the same frame can appear more than once.

The [sampling example](check_example.py) asks for four frames from a two-frame clip. It returns the first frame once and the second three times. To repeat the evaluation, supply the clips and both saved models.

## Notebook guide

- [00. Checking the video clips](notebooks/00_sanity_check_data.ipynb)
- [01. Training a baseline from scratch](notebooks/01_baseline_from_scratch.ipynb)
- [02. Fine-tuning the video model](notebooks/02_finetune_pretrained.ipynb)
- [03. Comparing predictions](notebooks/03_evaluation_and_figures.ipynb)

## Running the notebooks

Run the data check from the project root and inspect `splits.csv` before training. Run the baseline and fine-tuning notebooks with the same split. The evaluation notebook expects `baseline_best.pt` and `finetune_r3d18_best.pt`. Keep clips from one source recording in a single split and inspect the confusion matrix for strokes that the models repeatedly confuse.

If Jupyter is already installed, `python -m pip install -r requirements.txt` installs the remaining packages. The example tests `uniform_sample_indices` on empty, short and longer clips. It works without the videos.

```sh
# In a separate Python environment
python -m pip install jupyterlab -r requirements.txt
python check_example.py
jupyter lab
```

To regenerate the figures, review the installation cells and run the evaluation notebook. Saved outputs and execution counts have been cleared.
