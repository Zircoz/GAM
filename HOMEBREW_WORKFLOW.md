# Homebrew Update Workflow

This repository contains a GitHub Actions workflow `.github/workflows/homebrew.yml` that automatically updates the Homebrew formula in [Zircoz/homebrew-GAM](https://github.com/Zircoz/homebrew-GAM) when a new release tag is pushed.

## How it works

1.  The workflow is triggered when a tag matching `v*` (e.g., `v7.32.00`) is pushed to this repository.
2.  It downloads the release assets (binaries) associated with that tag from the GitHub Release.
    *   **Note:** The release and its assets must be available when the workflow runs. If the release is created manually, ensure assets are attached before pushing the tag (or push tag first, then upload assets, but the workflow might fail if assets are missing when it runs. Since `gh release download` is used, it expects the release to exist).
3.  It calculates the SHA256 checksums of the downloaded artifacts.
4.  It checks out the `Zircoz/homebrew-GAM` repository using a Personal Access Token (PAT).
5.  It runs `src/tools/update_formula.py` to update `Formula/gam7.rb` with the new version and SHA256 hashes.
6.  It commits and pushes the changes to `Zircoz/homebrew-GAM`.

## Prerequisites

To enable this workflow, you need to set up the following:

1.  **Personal Access Token (PAT):**
    *   Create a Fine-grained Personal Access Token or a Classic PAT with `repo` (Full control of private repositories) scope.
    *   The token must have permission to push to `Zircoz/homebrew-GAM`.
    *   Add this token as a repository secret named `HOMEBREW_TAP_TOKEN` in this repository (`Zircoz/GAM`).

## Workflow File

The workflow file is located at `.github/workflows/homebrew.yml`.

## Helper Script

The script `src/tools/update_formula.py` is used to parse and update the Ruby formula file.
