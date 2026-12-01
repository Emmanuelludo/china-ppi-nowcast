# Public forecast dashboard

[Open China PPI on GitHub Pages](https://emmanuelludo.github.io/china-ppi-nowcast/)

The headline shows the median and range of sector-first regression, economic/ML hybrid and product ridge. The three models had the lowest mean absolute errors over 115 shared validation months using the full product panel for days 11–20.

The page reads the saved forecast immediately and checks the public GitHub feed on opening, on refresh, and every five minutes while visible.

The daily nowcast generates `reports/dashboard.html` and `reports/headline.json`. After a successful run, the Pages publishing workflow copies the generated HTML to `index.html` on the `gh-pages` branch and requests a Pages build. A change to the published HTML on main also triggers publication.
