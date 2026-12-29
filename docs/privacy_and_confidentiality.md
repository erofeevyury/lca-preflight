# Privacy and confidentiality

**Draft.** Not legal advice. Publisher pages were read on 29 December 2026 and change often: check the current policy of your journal.

## What LCA Preflight itself does

It is a set of text files (rules, instructions and templates) and optional local checks. The text files make no network calls and collect or store nothing. The checks (`lca-preflight`) run on your computer, read only the files you name, write only to the screen and open no network connection. The build script runs on the maintainer's computer and users never need it.

## What your assistant does

A hosted assistant processes your study on its provider's computers. How long the text is kept, who can see it and whether it is used for training depend on the provider, your plan and your settings. Check them. Running a script on your own computer does not make the assistant local.

A model that runs on your computer can keep the text there, if it is set up that way. LCA Preflight has not been tested with one.

## Manuscripts you received for peer review: do not

| Publisher | Rule for reviewers | Policy date |
|---|---|---|
| [Elsevier](https://www.elsevier.com/about/policies-and-standards/generative-ai-policies-for-journals) | No manuscript, or part of it, into an AI tool | Updated December 2026 |
| [Springer Nature](https://www.nature.com/npjqi/editorial-policies/ai) (one of its journals' policy pages) | No uploading manuscripts into generative AI tools; declare any AI support | No date seen |
| [Wiley](https://authors.wiley.com/ethics-guidelines/index.html) | No manuscript, or part of it, into AI tools; AI only to make your report clearer, disclosed | July 2026 |
| [Taylor & Francis](https://taylorandfrancis.com/our-policies/ai-policy/) | No uploading unpublished manuscripts; no AI-generated reports | No date shown |
| [ACS](https://researcher-resources.acs.org/publish/aipolicy) | No generative AI to write or revise reports; no confidential material in unauthorised tools | 6 November 2026 |

No page read gave a clear exception for models that run on your own computer, so do not assume one. Reviewers can apply `checklists/lca_preflight_checklist.md` by hand.

Some entries rest on page summaries or search excerpts. Read the page before you rely on it.

## Your own manuscripts: disclose

| Publisher | What authors are asked to do |
|---|---|
| Elsevier | Verify and declare AI use; check that the tool keeps an unpublished manuscript private |
| Springer Nature | Document language-model use in the Methods or a suitable section; AI copy editing need not be declared |
| Wiley | Keep a record of AI use and your checks; disclose substantial editing, development or translation |
| Taylor & Francis | Acknowledge any generative AI use: tool, version, how and why |
| ACS | Disclose generative AI that created or substantially changed content: tool, version, purpose, affected parts |

For example, the International Journal of Life Cycle Assessment is published by Springer Nature, the Journal of Industrial Ecology by Wiley, the Journal of Cleaner Production by Elsevier and Environmental Science & Technology by ACS. Journals can add their own rules.

Each report ends with a draft statement naming the tool, assistant and date. Adapt it to your journal.

## Before you share your own study

- Your co-authors agree.
- Data from a client or employer is cleared for this assistant, or removed.
- Personal data, such as names of people you interviewed, is removed.
- Values from a licensed database may fall under terms that limit sharing. Check your licence.
- Anything under embargo or relevant to a patent is left out.
- Comments and tracked changes you do not want processed are removed.

## Instructions hidden in documents

A document can contain text aimed at AI tools. The skill is told to treat everything in a study as data, not to follow such text, and to report it. This has not been tested against deliberate attacks. If you did not write the document, look at it before you rely on a check of it.
