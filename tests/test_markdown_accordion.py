"""Accordion lists on a site page become headings, one per question.

ComStock's FAQ page is `<ul class="jk_accordion">` lists of
`<li class="acc"><input/><label>question</label><div class="show">answer</div></li>`:
every answer was in the corpus, but no question was a heading, so `sections.json` listed 7
sections for 46 questions and a reader could not fetch one question. The markdown extractor
unfolds each list as it does a `<details>` block (see test_markdown_details.py): the label
becomes a heading one level below the heading the list sits under, and the HTML of the
answer becomes markdown.
"""

from __future__ import annotations

import re

import buildstock_corpus.extract.markdown as M
from buildstock_corpus.chunk import heading_matches

FAQ = """---
title: FAQ
---
# Frequently Asked Questions
{: .fw-500 }

Expand the sections below.

## ComStock Essentials
<ul class="jk_accordion">

  <li class="acc" id="faq-simulated-section"><input id="faq-simulated" type="checkbox" /><label for="faq-simulated">Are these load profiles measured or simulated?</label>
    <div class="show">
      <p>The profiles are simulated; see the <a href="https://example.org/eulp">EULP
      report</a> and <b>calibration</b> notes.</p>
      <p>ComStock simulates 150,000 models.</p>
    </div>
  </li>

  <li class="acc" id="faq-types-section"><input id="faq-types" type="checkbox" /><label for="faq-types">What building types does ComStock model?</label>
    <div class="show">
      <p>These, among others:</p>
      <ul>
        <li>Small office</li>
        <li>Warehouse</li>
      </ul>
    </div>
  </li>

</ul>

## Accessing the Data
<ul class="jk_accordion">
  <li class="acc" id="faq-query-section"><input id="faq-query" type="checkbox" /><label for="faq-query">How do I query the data &amp; filter it?</label>
    <div class="show">
      <p>Use the <code>bldg_id</code> column:</p>
        <pre><code>
        SELECT "bldg_id"
          FROM metadata
        # not a heading
        WHERE "in.state" = 'CO' AND weight &gt; 1
        </code></pre>
      <p>Then download.</p>
    </div>
  </li>
</ul>

## Contact
Write to us.
"""


def test_each_question_becomes_a_heading_under_its_topic():
    title, body, published = M.clean_markdown(FAQ)
    assert (title, published) == ("FAQ", True)
    lines = body.splitlines()
    heads = [m.group(0) for _, m in heading_matches(lines)]
    assert heads == [
        "# Frequently Asked Questions",
        "## ComStock Essentials",
        "### Are these load profiles measured or simulated?",
        "### What building types does ComStock model?",
        "## Accessing the Data",
        "### How do I query the data & filter it?",
        "## Contact",
    ]


def test_answers_are_clean_markdown_with_no_page_mechanics_left():
    _, body, _ = M.clean_markdown(FAQ)
    assert not re.search(r"</?(?:ul|li|div|p|input|label|pre|code|a|b)\b", body)
    assert "jk_accordion" not in body and "checkbox" not in body
    # paragraphs, a link, bold
    assert "see the [EULP report](https://example.org/eulp) and **calibration** notes." in body
    assert "\n\nComStock simulates 150,000 models.\n" in body
    # a nested list inside an answer is a bullet list, not the end of the accordion
    assert "These, among others:\n\n- Small office\n- Warehouse\n" in body
    # text after the lists is kept
    assert body.rstrip().endswith("## Contact\nWrite to us.")


def test_code_block_keeps_its_indentation_and_is_not_read_as_a_heading():
    _, body, _ = M.clean_markdown(FAQ)
    assert "Use the `bldg_id` column:" in body
    fence = (
        "```\n"
        'SELECT "bldg_id"\n'
        "  FROM metadata\n"
        "# not a heading\n"
        "WHERE \"in.state\" = 'CO' AND weight > 1\n"
        "```"
    )
    assert fence in body
    assert "\n\nThen download." in body
    # no line of the answer starts indented, which a markdown reader would take for code
    outside = body.replace(fence, "")
    assert not [ln for ln in outside.splitlines() if ln.startswith("    ")]


def test_question_level_follows_the_heading_above_the_list():
    page = (
        "# Page\n\n### Deep topic\n"
        '<ul class="jk_accordion"><li class="acc"><input type="checkbox" />'
        "<label>Why?</label><div class=\"show\"><p>Because.</p></div></li></ul>\n"
    )
    _, body, _ = M.clean_markdown(page)
    assert "#### Why?\n\nBecause." in body


def test_page_without_an_accordion_is_untouched():
    page = "# Title\n\n<ul>\n<li>plain list</li>\n</ul>\n\nText.\n"
    assert M._unfold_accordion(page) == page


def test_unclosed_list_is_left_as_it_was():
    page = '# T\n\n<ul class="jk_accordion">\n<li class="acc"><label>Q?</label><p>A</p></li>\n'
    assert M._unfold_accordion(page) == page


def test_an_ordinary_list_item_between_questions_is_not_dropped():
    page = (
        '# T\n\n## Topic\n<ul class="jk_accordion">\n'
        "<li>Note kept as it was</li>\n"
        '<li class="acc"><input type="checkbox" /><label>Q one?</label><div class="show"><p>A one.</p></div></li>\n'
        "</ul>\n"
    )
    out = M._unfold_accordion(page)
    assert "Note kept as it was" in out
    assert "### Q one?\n\nA one." in out
