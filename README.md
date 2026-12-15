# Project CLEAR — Long Grove Bridge Clearance Monitor

A static, responsive presentation website for a student engineering prototype exploring camera-based vehicle detection and bridge-clearance warnings.

## Run locally

Open `index.html` in a browser. There are no build steps or server dependencies. The fonts load from Google Fonts when internet is available, with local font fallbacks.

## Publish on GitHub Pages

1. Create a **public** GitHub repository, such as `project-clear`.
2. Click **Add file → Upload files** and upload `index.html`, `styles.css`, `script.js`, `README.md`, and the complete `assets` folder. GitHub's web upload tool may require uploading the files in the `assets` folder separately; keep their paths inside `assets/`.
3. Commit the files to the `main` branch.
4. Open **Settings → Pages**.
5. Under **Build and deployment**, select **Deploy from a branch**, `main`, and `/ (root)`, then save.
6. GitHub will provide your published address, typically `https://YOUR_USERNAME.github.io/project-clear/`.

You can also upload all the files via GitHub Desktop or Git CLI and enable Pages as above.

## Google Colab prototype (new)

The website includes an actual screenshot at `assets/colab-prototype.png`, a technical explanation, and the exact experiment code in `prototype_colab.py`. This experiment uses OpenCV background subtraction and a fixed line at 35% of image height, **not trained truck AI or true physical height measurement**. Python code must be run separately in Google Colab; GitHub Pages only displays it.

## Important honesty and safety notes

- The **interactive demo is a manual simulation**, **not a real camera feed or AI measurement**. The slider supplies a known height; the site classifies that number against a fixed 102-inch threshold.
- The project currently consists of a documented concept and partially assembled hardware, **not a deployed operational warning system**.
- HUSKYLENS can recognize previously trained models, but recognition is not sufficient to calculate actual height. Real-world height estimation requires calibration and accuracy validation, particularly near the bridge's clearance.
- This website is not for operating real-world road traffic control or replacing official signage.

## Customize

- Edit text, project milestones, and future goals directly in `index.html`.
- Styles and colors live in `styles.css`.
- The simulated behavior and preset vehicle heights live in `script.js`.
- Photos in `assets/` were supplied by the project creator.

## Site structure

```
project-clear-site/
├── index.html
├── styles.css
├── prototype_colab.py
├── script.js
├── README.md
└── assets/
    ├── favicon.svg
    ├── mkr1000.jpg
    ├── huskylens.jpg
    ├── breadboard.jpg
    └── colab-prototype.png
```
