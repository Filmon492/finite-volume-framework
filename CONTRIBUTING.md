# Developing a numerical component

Start with the installation steps in the [README](README.md). Keep each change focused on one mathematical idea.

1. Open an issue that states the formula, a small example, and a property that can be tested.
2. Create a branch from an up-to-date main. For example, use `git switch -c feat/cell-averages`.
3. Implement the component under `src/conservation_laws/`. Keep formulas easy to compare with the mathematics. Explain any indexing conventions.
4. Add a test with an independently known answer. Explain the tolerance when it depends on discretization or quadrature error.
5. Run `python -m pytest -q` and the relevant example. Update the README when a new capability works.
6. Push the branch and open a pull request. Link its issue with `Closes #123`, replacing the number. Include the test results and remaining limitations.
7. Review the diff and the GitHub Actions results before merging. Keep generated files, local environments and personal documents out of commits.
