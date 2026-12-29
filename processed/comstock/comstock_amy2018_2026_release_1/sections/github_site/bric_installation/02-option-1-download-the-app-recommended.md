<!-- comstock comstock_amy2018_2026_release_1 | github_site | docs/for_developers/bric_installation.md | status: site_page | source_url: https://github.com/NatLabRockies/ComStock.github.io/blob/13449c66a4a998991212fbe618cdd7860ebd9796/docs/for_developers/bric_installation.md | publication_url: https://natlabrockies.github.io/ComStock.github.io/docs/for_developers/bric_installation.html | corpus_version: comstock_amy2018_2026_release_1-v1 | corpus_path: github_site/docs/for_developers/bric_installation.md | section: Option 1: Download the app (recommended) | lines: 17-75 -->
## Option 1: Download the app (recommended)

### Download

1.	Download the zip file for your computer. These links always get the latest release; release notes and earlier versions are on the [releases page](https://github.com/NatLabRockies/buildstock-rate-impact-calculator/releases).

    | Computer | File |
    |---|---|
    | Windows | [BRIC-win-64.zip](https://github.com/NatLabRockies/buildstock-rate-impact-calculator/releases/latest/download/BRIC-win-64.zip) |
    | Mac with Apple silicon (M1 or newer) | [BRIC-osx-arm64.zip](https://github.com/NatLabRockies/buildstock-rate-impact-calculator/releases/latest/download/BRIC-osx-arm64.zip) |
    | Mac with an Intel processor | [BRIC-osx-64.zip](https://github.com/NatLabRockies/buildstock-rate-impact-calculator/releases/latest/download/BRIC-osx-64.zip) |
    | Linux | [BRIC-linux-64.zip](https://github.com/NatLabRockies/buildstock-rate-impact-calculator/releases/latest/download/BRIC-linux-64.zip) |

    On a Mac, choose **Apple menu → About This Mac**. "Chip: Apple M…" means Apple silicon; "Processor: Intel…" means Intel.

2.	**Windows only:** before extracting, right-click the zip file, choose **Properties**, check **Unblock** (if shown), and click **OK**. This prevents security warnings later.
3.	Extract the zip. On Windows, right-click it and choose **Extract All...**; on a Mac, double-click it. Extract it anywhere (for example, Downloads). You can delete the folder once the app has set itself up.

### Start the app

Open the extracted folder and double-click:

- **Windows:** `Start BRIC.cmd`
- **macOS:** `Start BRIC.command`
- **Linux:** `start-bric.sh` (or run `./start-bric.sh` in a terminal)

A window with some text opens, followed by the app in your web browser.

The **first time** you start a new version, the app sets itself up before opening. This takes a minute or so and needs about 1.5 GB of free disk space. Later starts take a few seconds.

To stop the app, click **Quit app** at the bottom of the app's sidebar, or close the text window. The app also stops on its own about 2 minutes after you close its browser tab.

#### Security warnings

The app isn't signed with a Microsoft or Apple certificate yet, so the first start may show a warning:

- **Windows, "Windows protected your PC":** click **More info**, then **Run anyway**. For an "Open File – Security Warning," click **Run**.
- **macOS, "cannot be opened because it is from an unidentified developer":** right-click (or Control-click) `Start BRIC.command`, choose **Open**, then click **Open** again. You only need to do this once.

### Updating and uninstalling

- **Update:** download and extract the new version's zip, and start it the same way. It sets itself up once and removes the previous version.
- **Uninstall:** delete the app's folder:
  - Windows: `%LOCALAPPDATA%\BRIC` (paste this into the File Explorer address bar)
  - macOS: `~/Library/Application Support/BRIC`
  - Linux: `~/.local/share/BRIC`

Updating or uninstalling never touches your downloaded data, projects, or saved OpenEI API key. These live in the **Data Directory** shown in the app's **Setup** panel (by default, `Documents/buildstock_results`).

### If the app stops unexpectedly

If the app stops on its own (the browser shows a connection error), the text window stays open and shows the end of the app's log. Please send that log file to the BRIC developers by [opening an issue](https://github.com/NatLabRockies/buildstock-rate-impact-calculator/issues). Logs of the last 10 runs are kept in:

- Windows: `%LOCALAPPDATA%\BRIC\logs`
- macOS: `~/Library/Logs/BRIC`
- Linux: `~/.local/state/BRIC`

Next, set up your [OpenEI API key](#openei-api-key-optional).

