[Back to my profile](README.md)

# 2027 learning roadmap

My goal is to build and deploy reliable software and learn how to evaluate the models I use. These skills can overlap in a single application. The checklists are suggested ways to test my understanding.

<p align="center">
  <a href="#full-stack"><img src="assets/full-stack.svg" width="99%" alt="Full-stack development"></a><br>
  <a href="#ensemble"><img src="assets/ensemble.svg" width="49%" alt="Ensemble learning and boosting"></a>
  <a href="#networks"><img src="assets/networks.svg" width="49%" alt="Neural networks"></a><br>
  <a href="#vision"><img src="assets/vision.svg" width="49%" alt="Computer vision"></a>
  <a href="#agents"><img src="assets/agents.svg" width="49%" alt="Agentic workflows"></a>
</p>

<a name="full-stack"></a>

## Full-stack

**Deploy an application**

Trace a request from the interface through the API to a database transaction and back.

<details>
<summary>Practice and testing checklist</summary>

- [ ] Define a relational schema with primary keys, foreign keys and constraints. Apply migrations to an empty PostgreSQL database.
- [ ] Connect a web interface to the backend. Test valid requests, invalid input and attempts to read another user’s data.
- [ ] Force a write to fail halfway through a transaction. Confirm that no partial data persists.
- [ ] Deploy the application, verify a full user flow and document how to restore a backup.

</details>

<a name="ensemble"></a>

## Ensemble learning

**When does combining models improve generalisation?**

Use the same Kaggle dataset, split and metric for each experiment. Reserve the test set for the final comparison.

| Strategy | Experiment | What to check |
| --- | --- | --- |
| Bagging | Compare a single tree, bagged trees and a random forest. | How much do scores vary across folds? |
| AdaBoost | Fit shallow trees and inspect how misclassified examples gain weight. | Do a few noisy labels dominate later rounds? |
| Gradient boosting | Fit each new tree to the negative gradient of the loss. For squared error, inspect the residuals. | When does validation loss stop improving? |
| Stacking | Train a meta-model on out-of-fold predictions. | Does it beat a simple average without data leakage? |

<details>
<summary>Boosting experiments and evaluation</summary>

- [ ] Compare XGBoost and LightGBM under the same time budget. Record validation score, training time and number of trees.
- [ ] Compare learning rates of 0.1 and 0.03 with early stopping. Plot validation loss against boosting rounds.
- [ ] Change maximum depth or leaf count while holding other settings fixed. Compare training and validation scores.
- [ ] Test row and feature subsampling and L2 regularisation separately. Record which changes improve validation performance.
- [ ] Freeze the configuration, evaluate once on the holdout and compare errors with the single-tree baseline.

</details>

<a name="networks"></a>

## Neural networks

**How does a network learn from prediction errors?**

Trace a forward pass from inputs to predictions, compute the loss and follow its gradients back through the layers.

<details>
<summary>Training and debugging checklist</summary>

- [ ] Implement a small multilayer perceptron in NumPy and check selected gradients with finite differences.
- [ ] Recreate the same network in PyTorch. Match initial weights and compare outputs and gradients.
- [ ] Overfit one small batch to check the training loop. Inspect activation and gradient magnitudes.
- [ ] Compare SGD with momentum and Adam under equal training budgets. Tune their learning rates independently.
- [ ] Use training and validation curves to compare dropout, weight decay and early stopping.

</details>

<a name="vision"></a>

## Computer vision

**Evaluate a CNN**

Measure how image preprocessing and changes in input quality affect predictions.

<details>
<summary>Practice and testing checklist</summary>

- [ ] Implement image resizing, colour conversion and normalisation. Check tensor dimensions and pixel ranges.
- [ ] Train a small CNN and track training and validation loss. Compare it with a simpler baseline.
- [ ] Change one preprocessing step at a time. Compare per-class recall and confusion matrices on the same evaluation set.
- [ ] Test changes in lighting, blur and framing. Review incorrect predictions and record where the model fails.

</details>

<a name="agents"></a>

## Agentic workflows

**Test a tool-using LLM**

Check whether the model selects an appropriate tool and grounds its answer in the result.

<details>
<summary>Practice and testing checklist</summary>

- [ ] Define typed inputs and outputs for one read-only tool. Validate arguments before execution.
- [ ] Build evaluation cases that cover direct answers, tool calls, missing information and ambiguous requests.
- [ ] Simulate timeouts, malformed responses and permission failures. Check that retries are bounded.
- [ ] Compare with a simpler workflow. Record task accuracy, unsupported claims, latency and cost per request.

</details>

