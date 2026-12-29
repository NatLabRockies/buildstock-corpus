<!-- comstock comstock_amy2018_2026_release_1 | github_site | docs/for_developers/bric_installation.md | status: site_page | source_url: https://github.com/NatLabRockies/ComStock.github.io/blob/13449c66a4a998991212fbe618cdd7860ebd9796/docs/for_developers/bric_installation.md | publication_url: https://natlabrockies.github.io/ComStock.github.io/docs/for_developers/bric_installation.html | corpus_version: comstock_amy2018_2026_release_1-v1 | corpus_path: github_site/docs/for_developers/bric_installation.md | section: Option 2: Install with pixi | lines: 76-101 -->
## Option 2: Install with pixi

Use this option if you want to change the code, or if Option 1 doesn't work on your computer. Installing pixi may need administrator rights.

1.	Install [pixi](https://pixi.prefix.dev/latest/installation/), then open a new terminal so the `pixi` command is found.
2.	Get the code, either by cloning it or by downloading the ZIP from the [repository](https://github.com/NatLabRockies/buildstock-rate-impact-calculator) (**Code → Download ZIP**) and unzipping it:

    ```bash
    git clone https://github.com/NatLabRockies/buildstock-rate-impact-calculator.git
    cd buildstock-rate-impact-calculator
    ```

3.	From the project folder, install the environment. The first run takes a few minutes.

    ```bash
    pixi install
    ```

4.	Start the app, then open the address it prints (usually `http://localhost:8501`) in your browser:

    ```bash
    pixi run app
    ```

To stop the app, click **Quit app** at the bottom of the app's sidebar or press `Ctrl+C` in the terminal. The app also stops on its own about 2 minutes after you close its last browser tab.

