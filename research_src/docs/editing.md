# How to edit this site

This page is for whoever maintains the site. Every page is a plain-text Markdown file you can edit right on GitHub. The site rebuilds itself about a minute after you save.

## Edit an existing term

1. Open the page with the term and select the pencil icon at the top right of the page. It opens the file on GitHub.
2. Change the text and select **Commit changes**.
3. Wait about a minute, then refresh the site.

## Add a new term

Copy this block into the right module page, under the right section heading, and fill it in:

```markdown
### Term name {#term-name}
One-sentence definition. Add more detail after the first sentence if needed.

<span class="pt-example">PT example:</span> A short physical therapy example.

!!! tip "Exam tip"
    One or two sentences on what students commonly get wrong.
```

Rules that keep the site working:

- The heading must start with `###` and end with `{#an-anchor}`, using lowercase letters and hyphens, and the anchor must not already be used on that page. That is how the term gets into the A to Z glossary automatically.
- The **first sentence** under the heading becomes the term's glossary definition, so make it stand on its own.
- The two lines under `!!! tip "Exam tip"` must be indented with four spaces.
- To add a formula, put it on its own lines between `\[` and `\]`, for example `\[ NNT = \frac{1}{ARR} \]`.

## Link to another term

Link with the page file name and the term's anchor: `[sensitivity](05-diagnostic-accuracy.md#sensitivity)`. On the same page, the anchor alone is enough: `[sensitivity](#sensitivity)`.

## Add a whole new page

Create a new `.md` file in `research_src/docs/`, then add it to the `nav:` list in `research_src/mkdocs.yml`.

## If a change doesn't show up

Open the **Actions** tab of the repository. A red ✗ next to your change means the build stopped. Select it to see why. The usual cause is a link to an anchor that doesn't exist. Fix the file and commit again.
