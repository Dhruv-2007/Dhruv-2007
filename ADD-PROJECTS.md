# Add a project

1. Copy `projects/01-smart-report-studio.json` to a new file such as `projects/02-project-name.json`. The filename controls the order.
2. Change the title, HTTPS link, description and tools. Keep the description to one or two sentences.
3. Set `image` to the screenshot path under `assets/`, or use an empty string. You can add an optional `alt` field describing what the screenshot shows.
4. From the profile folder, run `py build.py` on Windows or `python3 build.py` on macOS or Linux. Python 3.9 or later is sufficient. No packages are required.

For Smart Report Studio, place the screenshot at `assets/smart-report-studio.png` and run the build again. Until then, the card skips the image entirely.

The script writes only between the project markers in README.md. Edit project content in the JSON files and everything else directly in the README. Cards appear in pairs. An unpaired final card spans the row.

The build runs locally. GitHub displays the generated README and images directly. The preview PNG is a static design reference and does not update when you run the script.
