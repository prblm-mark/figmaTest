"""Markup fragments for the record screens (Article View / Edit / Steps).

ONE source for every fragment: _generate.py builds the three templates from these, and the
component demos were generated from the same functions, so a demo can never show markup the
screen does not render (feedback: a renderer silently drops component markup).

Figma: Lus07xi8pPXLN87sQIyrEt · View & Edit page (3842:146669) · kit section 3861:1902.
Content is what the Figma screens show; step titles/openings are the Hub rows in
steps_data.py (copied from the ArticleSteps prototype; content only — no styling is taken from it).
"""
import json
import re
from html import escape as e

IMG = "../../../../img/record/article-thumb.jpg"  # relative to src/cc/templates/RecordScreen/
PARA_SEP = "\n\n"


def icon(name, cls=""):
    c = f' class="{cls}"' if cls else ""
    return f'<i data-lucide="{name}"{c} aria-hidden="true"></i>'


def btn(label, kind="secondary", size="", icon_left=None, icon_only=False, attrs="", tag="button", href="#"):
    cls = f"btn btn--{kind}" + (f" btn--{size}" if size else "") + (" btn--icon" if icon_only else "")
    inner = (icon(icon_left) if icon_left else "") + ("" if icon_only else f"<span>{e(label)}</span>")
    aria = f' aria-label="{e(label)}"' if icon_only else ""
    if tag == "a":
        return f'<a class="{cls}" href="{href}"{aria}{attrs}>{inner}</a>'
    return f'<button type="button" class="{cls}"{aria}{attrs}>{inner}</button>'


def chip(label, kind="tertiary", size="xs"):
    """Linked value chip — Button Tertiary xs (view tags, viewer companies)."""
    return btn(label, kind, size, tag="a")


# ── RecordHeader → CC Header Type=Record ─────────────────────────────
def record_header(record_type, title, mode, view_href="ArticleView.html", edit_href="ArticleEdit.html",
                  secondary=("Add", "plus", ""), more=None, save_href=None, pins=None):
    """secondary: the view header's one Secondary button (label, icon, attrs); more: its kebab items.
    Defaults are the Article's; other record types pass their own (Contact, 2026-10-07)."""
    # Every header button has an icon, and its label sits in .cc-header__btn-label, which the
    # mobile container query hides — icon-only below 768 (the agreed CC header rule; Figma
    # 4105:3637). aria-label keeps the name once the label is display:none.
    def hbtn(label, kind, ic, tag="button", href="#", attrs="", icon_cls=""):
        inner = f'{icon(ic, icon_cls) if icon_cls else icon(ic)}<span class="cc-header__btn-label">{e(label)}</span>'
        cls = f"btn btn--{kind}"
        if tag == "a":
            return f'<a class="{cls}" href="{href}" aria-label="{e(label)}"{attrs}>{inner}</a>'
        return f'<button type="button" class="{cls}" aria-label="{e(label)}"{attrs}>{inner}</button>'
    if mode == "confirm":
        # Workflow confirmation step: the article as View draws it, read-only; Edit goes back to the
        # form, Confirm submits (code-first, 2026-10-05; TASK-531782 Q3). Two buttons, no kebab.
        actions = (hbtn("Edit", "secondary", "pencil", tag="a", href=edit_href, attrs=' data-keep-width')
                   + hbtn("Confirm", "primary", "check", attrs=' data-backend-todo="record-workflow-confirm"'))
    elif mode == "edit":
        # Delete sits between Cancel and Save as Button Type=Alert (Figma 60:2407) and asks first
        # (designer, 2026-10-05; Hub TASK-531782 Q2). It is the one Edit exception to the
        # one-primary + one-secondary rule: Save stays the page's only primary. Cancel is a
        # text-only tertiary on desktop; on mobile, where the labels collapse, it shows its icon and a
        # Secondary border.
        actions = (hbtn("Cancel", "tertiary cc-header__btn--bordered-mobile", "x", tag="a", href=view_href, attrs=' data-keep-width',
                        icon_cls="cc-header__btn-icon--mobile")
                   + hbtn("Delete", "alert", "trash-2", attrs=' aria-haspopup="dialog" data-record-modal-open="modal-delete"')
                   + hbtn("Save", "primary", "check", attrs=(
                       # Demo only: Save returns to the View so the workflow can be walked (RecordScreen.js).
                       # TODO(backend:RecordScreen) record-save: the real Save posts the form, then shows the View.
                       f' data-demo-href="{save_href}" data-backend-todo="record-save"' if save_href else "")))
    else:
        actions = (hbtn(secondary[0], "secondary", secondary[1], attrs=secondary[2])
                   + hbtn("Edit", "primary", "pencil", tag="a", href=edit_href, attrs=' data-keep-width')
                   + record_kebab(more or RECORD_MORE, pins=pins))
    return f'''<div class="cc-header-cq">
        <header class="cc-header cc-header--record">
          <div class="cc-header__title-block">
            <div class="cc-header__title-block-text">
              <p class="cc-header__record-type">{e(record_type)}</p>
              <h1 class="cc-header__title">{e(title)}</h1>
            </div>
          </div>
          <div class="cc-header__actions">{actions}</div>
        </header>
        </div>'''


# The CC header rule (designer, 2026-09-30; Figma CC Header 4105:3640): the header carries at most
# ONE primary and ONE secondary button — every other action goes in the kebab menu at its right
# edge. The Article record's four icon actions from the live screen are those extra actions.
RECORD_MORE = [
    ("Live view", "external-link", ' href="#" target="_blank" rel="noopener" data-backend-todo="record-live-view"'),
    ("Related items", "link-2", ' href="#" data-backend-todo="record-related-items"'),
    ("Go to list", "list", ' href="../ListingScreen/Articles.html" data-keep-width'),
    ("Copy", "copy", ' href="#" data-backend-todo="record-copy"'),
]


def action_id(label):
    """A pinnable action's stable id (RecordPins.js saves these, not labels)."""
    return re.sub(r"[^a-z0-9]+", "-", label.lower()).strip("-")


def record_kebab(items=RECORD_MORE, pins=None):
    """pins: a record type turns on pinning (RecordPins.js, code-first 2026-10-14) — each row gains a pin
    button and the pinned actions show on the page, saved per user per record type."""
    if pins:
        rows = "".join(f'<li role="none" data-action-id="{action_id(label)}" data-action-icon="{ic}"><a class="dropdown-item dropdown-item--sm" role="menuitem"{attrs}>'
                       f'{icon(ic)}<span data-text="{e(label)}">{e(label)}</span></a></li>' for label, ic, attrs in items)
    else:
        rows = "".join(f'<li role="none"><a class="dropdown-item dropdown-item--sm" role="menuitem"{attrs}>{icon(ic)}<span data-text="{e(label)}">{e(label)}</span></a></li>'
                       for label, ic, attrs in items)
    root = f' data-record-pins="{pins}"' if pins else ""
    return f'''<div class="dropdown"{root}>
            <button class="cc-header__kebab dropdown__trigger" type="button" aria-haspopup="menu" aria-expanded="false" aria-label="More actions">{icon("ellipsis-vertical")}</button>
            <div class="dropdown__panel" role="menu" aria-label="More actions">
              <ul class="dropdown__list">{rows}</ul>
            </div>
          </div>'''


# ── RecordTabs ───────────────────────────────────────────────────────
def record_tabs(active, steps_count=8, actions=False, back="ArticleView.html", sidebar=None, form=None, save_todo="steps-import-save", tabs=None, help_toggle=False):
    """sidebar: None = no toggle (Steps); True / False = the "Show sidebar" switch and its default
    (View on, Edit off — designer, 2026-09-29). Desktop only (RecordTabs.css)."""
    def tab(label, href, is_active, count=None):
        cur = ' aria-current="page"' if is_active else ""
        cls = "record-tab record-tab--active" if is_active else "record-tab"
        c = f'<span class="record-tab__count" aria-label="{count} steps">{count}</span>' if count else ""
        return f'<a class="{cls}" href="{href}"{cur} data-keep-width>{e(label)}{c}</a>'
    acts = ""
    if sidebar is not None:
        on = "true" if sidebar else "false"
        active_cls = " toggle--active" if sidebar else ""
        acts = ('<div class="record-tabs__actions">'
                '<span class="record-tabs__sidebar-toggle">'
                f'<button class="toggle toggle--xxs{active_cls}" type="button" role="switch" aria-checked="{on}" '
                'aria-labelledby="record-sidebar-label" aria-controls="record-sidebar" data-record-sidebar>'
                '<span class="toggle__track"><span class="toggle__knob"></span></span></button>'
                '<span id="record-sidebar-label">Show sidebar</span></span></div>')
    if help_toggle:
        # Help mode "Show help" (Contact Edit, 2026-10-09): one switch shows or hides every help line.
        # Off by default, as the legacy edit form's hidden EditFormHelpDiv; saved per viewer
        # (FieldRow.js). Only shown in that mode (FieldRow.css). Same Toggle as "Show sidebar".
        acts = ('<div class="record-tabs__actions record-tabs__actions--help">'
                '<span class="record-tabs__sidebar-toggle record-tabs__help-toggle">'
                '<button class="toggle toggle--xxs" type="button" role="switch" aria-checked="false" '
                'aria-labelledby="record-help-label" data-record-help>'
                '<span class="toggle__track"><span class="toggle__knob"></span></span></button>'
                '<span id="record-help-label">Show help</span></span></div>')
    if actions:
        acts = ('<div class="record-tabs__actions">'
                + '<a class="btn btn--secondary btn--sm record-tabs__import" href="ArticleStepImport.html" data-keep-width><span>Import</span></a>'
                + ('<button type="button" class="btn btn--primary btn--sm" aria-label="Add a step" '
                   'data-record-modal-open="modal-add-step" aria-haspopup="dialog">'
                   f'{icon("plus")}<span class="record-tabs__btn-label">Add</span></button>')
                + '</div>')
    if form:
        # A form under the tabs (Import step, designer 2026-09-30): the tab actions become the
        # form's Cancel / Save, and the tabs stay so Details still leads back to the article.
        # Icon + label, the label hidden on mobile (RecordTabs.css) like + Add — at ~390 the tabs
        # and Cancel / Save ran into each other (designer, 2026-09-30).
        acts = ('<div class="record-tabs__actions">'
                f'<a class="btn btn--secondary btn--sm" href="{form}" aria-label="Cancel" data-keep-width>'
                f'{icon("x")}<span class="record-tabs__btn-label">Cancel</span></a>'
                f'<a class="btn btn--primary btn--sm" href="{form}" aria-label="Save" data-keep-width data-backend-todo="{save_todo}">'
                f'{icon("check")}<span class="record-tabs__btn-label">Save</span></a>'
                '</div>')
    # tabs: [(key, label, href)] for other record types (Contact's eleven, 2026-10-07); the list
    # scrolls sideways when they do not fit (RecordTabs.js).
    if tabs:
        items = "\n          ".join(tab(label, href, active == key) for key, label, href in tabs)
    else:
        items = tab("Details", back, active == "details") + "\n          " + tab("Article steps", "ArticleSteps.html", active == "steps", steps_count)
    return f'''<nav class="record-tabs" aria-label="Record sections">
        <div class="record-tabs__list">
          {items}
        </div>{acts}
      </nav>'''


# ── MediaMeta / MediaPicker ──────────────────────────────────────────
MEDIA = [("Alt text", "Affino 9.0.11.25 - The Refinement Update"), ("File name", "ai-1786980189773-12-4bd8a8.jpg"),
         ("File size", "108 KB"), ("Dimensions", "800 × 800")]


def media_meta(src=IMG, rows=None):
    """View-mode image value: thumbnail + alt-text caption; the file facts sit behind an
    "Image details" button in a DS Dropdown panel (designer chose layout B, 2026-09-29 —
    the Google Drive / Photos "details" pattern). Dropdown.js owns open / outside-click / Escape."""
    rows = rows or MEDIA
    alt = rows[0][1]
    rows = "".join(f'<dt class="media-meta__term">{e(a)}</dt><dd class="media-meta__value">{e(b)}</dd>' for a, b in rows)
    return f'''<div class="media-meta">
              <img class="media-meta__thumb" src="{src}" alt="{e(alt)}">
              <div class="media-meta__summary">
                <div class="media-meta__caption">{e(alt)}</div>
                <div class="dropdown media-meta__info" data-dropdown="stay-open">
                  <button type="button" class="btn btn--secondary btn--xs dropdown__trigger" aria-expanded="false" aria-haspopup="dialog"><i data-lucide="info" aria-hidden="true"></i><span>Image details</span></button>
                  <div class="dropdown__panel media-meta__panel" role="dialog" aria-label="Image details">
                    <dl class="media-meta__list">{rows}</dl>
                  </div>
                </div>
              </div>
            </div>'''


def media_picker(label, src=None, modal="modal-media", placeholder="image"):
    """Empty slot: placeholder + Choose file. Filled: the image + pencil (change) + trash (remove)
    (designer, 2026-09-29). Both action sets are rendered; `media-picker--empty` shows one, so
    choosing or removing an image flips it client-side (Selector.js / MediaPicker.js)."""
    thumb = f'<img src="{src}" alt="">' if src else icon(placeholder)
    empty = "" if src else " media-picker--empty"
    return f'''<div class="media-picker{empty}" data-media-picker>
              <button type="button" class="media-picker__thumb" aria-label="Choose {e(label)}" aria-haspopup="dialog" data-selector-open="{modal}" data-placeholder-icon="{placeholder}">{thumb}</button>
              <div class="media-picker__actions">
                {btn("Choose file", "secondary", "sm", icon_left="upload", attrs=f' aria-label="Choose {e(label)}" aria-haspopup="dialog" data-selector-open="{modal}" data-media-choose')}
                {btn(f"Edit {label}", "secondary", "sm", icon_left="pencil", icon_only=True, attrs=f' aria-haspopup="dialog" data-selector-open="{modal}" data-media-edit')}
                {btn(f"Remove {label}", "secondary", "sm", icon_left="trash-2", icon_only=True, attrs=' data-media-remove')}
              </div>
            </div>'''


# ── FieldRow (view) ──────────────────────────────────────────────────
class Html(str):
    """Markup passed where a view row / fact list expects text: view_row(kind="text") keeps it unescaped.
    Lets a value carry a control (email + copy button) without a new row kind."""


def copy_value(text, what, copy=None, href=None):
    """A value with a Copy button (code-first, 2026-10-15). Emails first (Markus: "a big usability deal"),
    then phone numbers and web addresses (Mark). `copy` is what lands on the clipboard when it differs from
    the text shown; `href` makes the value a link (a web address opens in a new tab). RecordScreen.js copies,
    swaps the icon to a tick and announces it."""
    if not text or text == "-":
        return "-"
    copy = copy or text
    title = f"Copy {what}"
    shown = (f'<a class="copy-value__text copy-value__link" href="{e(href)}" target="_blank" rel="noopener noreferrer">{e(text)}</a>'
             if href else f'<span class="copy-value__text">{e(text)}</span>')
    return Html(f'<span class="copy-value">{shown}'
                f'<button type="button" class="copy-value__btn" data-copy-value="{e(copy)}" data-copy-title="{e(title)}" '
                f'aria-label="{e(title)}: {e(text)}" title="{e(title)}">'
                f'{icon("copy", "copy-value__icon copy-value__icon--copy")}{icon("check", "copy-value__icon copy-value__icon--done")}</button></span>')


def email_copy(addr):
    return copy_value(addr, "email address")


def phone_copy(number):
    """Shown as written; copied as digits (and a leading +) so it pastes straight into a dialler."""
    if not number or number == "-":
        return "-"
    digits = number.strip()
    if digits.startswith("+"):
        digits = digits.replace("(0)", "")   # "+44 (0)20 …" dials as +4420…, not +44020…
    return copy_value(number, "phone number", copy=re.sub(r"(?!^\+)[^\d]", "", digits))


def web_copy(url):
    """A web address: a link that opens in a new tab, plus Copy (copies the full URL)."""
    if not url or url == "-":
        return "-"
    return copy_value(re.sub(r"^https?://", "", url).rstrip("/"), "web address", copy=url, href=url)


# Colour-coded topics (Markus, 2026-10-15): live colours a topic from its own setting; the demo gives a few
# topics an accent so the chips read as the live ones do. Unlisted topics stay neutral.
# TODO(backend:RecordScreen) record-topic-colours: each topic's colour → the topic's own colour setting
# Hues are limited to accents that pass 4.5:1 in both themes (see RecordScreen.css, Colour-coded topics).
TOPIC_HUES = {"Commerce": "emerald", "Ecommerce": "emerald", "eMedia": "emerald", "Control": "violet-radix",
              "Publishing and Media": "emerald"}


def topic_chip(name):
    hue = TOPIC_HUES.get(name)
    if not hue:
        return chip(name)
    # Same linked chip as every tag (Button Tertiary xs), re-coloured by the topic's accent.
    return f'<a class="btn btn--tertiary btn--xs topic-chip topic-chip--{hue}" href="#"><span>{e(name)}</span></a>'


def topic_tags(names):
    if not names:
        return "-"
    return Html('<div class="field-row__tags">' + "".join(topic_chip(t) for t in names) + '</div>')


EMPTY = (None, "", "-", "—", "–")


def is_empty(value):
    """No content to show. View screens leave the field out entirely rather than print a dash (Mark,
    2026-10-16: a rule for ALL view screens)."""
    if isinstance(value, (list, tuple)):
        return not value
    return value in EMPTY or (isinstance(value, str) and not value.strip())


def field_note(nid, note):
    """Field note (Affino 10.1 U7, code-first 2026-11-02): an always-visible line under a value or
    control saying what the setting really does, optionally ending in a link to the screen that
    controls it. `note` is a string, or (text, link_label, href) — the link ends the line."""
    if isinstance(note, (tuple, list)):
        text, link_label, href = note
        body = f'{e(text)} <a href="{e(href)}">{e(link_label)}</a>.'
    else:
        body = e(note)
    return (f'<p class="field-row__note" id="{nid}">'
            f'<i data-lucide="info" class="field-row__note-icon" aria-hidden="true"></i>'
            f'<span>{body}</span></p>')


def view_row(label, kind, value=None, compact=False, note=None):
    # Media with no value draws the demo image, so it is the one kind an empty value does not hide.
    if kind != "media" and is_empty(value):
        return ""
    mods = ["field-row"]
    if compact:
        mods.append("field-row--compact")
    if kind in ("paragraph", "media", "rich"):
        mods.append(f"field-row--{'paragraph' if kind == 'rich' else kind}")
    if kind == "tags":
        val = '<div class="field-row__tags">' + "".join(chip(t) for t in value) + '</div>'
    elif kind == "ordered":
        val = '<ol class="ordered-list-view">' + "".join(f"<li>{e(t)}</li>" for t in value) + '</ol>'
    elif kind == "media":
        val = media_meta(rows=value) if value else media_meta()
    elif kind == "rich":
        # Rich text (HTML body) — value is [(tag, text)]; code-first, flagged for Figma (2026-09-29)
        val = '<div class="field-row__rich">' + "".join(f"<{t}>{e(x)}</{t}>" for t, x in value) + '</div>'
    elif kind == "paragraph":
        paras = value if isinstance(value, list) else [value]
        val = "".join(f"<p>{e(p)}</p>" for p in paras)
    elif kind == "html":
        val = value  # pre-built markup (Avatar, badges): the caller escapes its own text
    else:
        val = value if isinstance(value, Html) else e(value)
    if note:
        val += field_note(f"{_slug(label)}-note", note)
        mods.append("field-row--has-note")
    return f'''<div class="{' '.join(mods)}">
            <dt class="field-row__label">{e(label)}</dt>
            <dd class="field-row__value">{val}</dd>
          </div>'''


# ── FieldRow (edit) ──────────────────────────────────────────────────
_uid = [0]


def _slug(label):
    return "".join(ch for ch in label.lower() if ch.isalnum())[:24]


def _id(label):
    _uid[0] += 1
    return "f-" + _slug(label) + f"-{_uid[0]}"


def ordered_list(fid, label, items, modal=None, described=""):
    """OrderedList (src/cc/patterns/OrderedList) — a short list whose order is the value, reordered in
    place (Mark, 2026-10-19: v1 shows the whole list on the page, so no modal). `items` are names or
    (key, name). Kind=Fixed reorders only; a `modal` makes it Kind=Selectable: a remove button per row
    and Select, the Multi Select Modal. OrderedList.js numbers the rows and disables the end arrows."""
    pairs = [i if isinstance(i, tuple) else (i, i) for i in items]
    rows = "".join(f'''<li class="ordered-list__row" data-ordered-list-key="{e(k)}">
                <span class="ordered-list__grip" data-ordered-list-grip title="Drag to reorder" aria-hidden="true">{icon("grip-vertical")}</span>
                <span class="ordered-list__position">{n}</span>
                <span class="ordered-list__label">{e(t)}</span>
                <span class="ordered-list__actions">{btn(f"Move {t} up", "tertiary", "xs", icon_left="arrow-up", icon_only=True, attrs=' data-ordered-list-move="up"' + (" disabled" if n == 1 else ""))}{btn(f"Move {t} down", "tertiary", "xs", icon_left="arrow-down", icon_only=True, attrs=' data-ordered-list-move="down"' + (" disabled" if n == len(pairs) else ""))}{btn(f"Remove {t}", "tertiary", "xs", icon_left="x", icon_only=True, attrs=" data-ordered-list-remove") if modal else ""}</span>
              </li>''' for n, (k, t) in enumerate(pairs, 1))
    select = btn("Select", "secondary", "sm", attrs=f' data-ordered-list-select="{modal}" aria-haspopup="dialog"') if modal else ""
    return f'''<div class="ordered-list" data-ordered-list>
              <ol class="ordered-list__items" id="{fid}" aria-label="{e(label)}" data-empty="None selected"{described}>{rows}</ol>
              <input type="hidden" name="{fid}" value="{e(",".join(k for k, _ in pairs))}" data-ordered-list-value>
              <p class="ordered-list__live" aria-live="polite" data-ordered-list-live></p>
              {select}
            </div>'''
    # TODO(backend:RecordScreen) ordered-list-value: hidden input = keys in order → the field's v1 value on Save


ERROR_TARGETS = []  # (label, message, field id) for the validation summary — filled by edit_row(error=…)


def edit_row(label, kind, value="", required=False, help_text=None, tags=None, modal=None, placeholder="None selected", options=None, error=None, file_icon="file-audio", fid=None, attrs="", note=None):
    fid = fid or _id(label)   # fid: a grid row passes its own, so repeated rows keep unique ids
    if error:
        ERROR_TARGETS.append((label, error, fid))
    req = '<span class="field-row__required" aria-hidden="true">*</span>' if required else ""
    reqattr = " required aria-required=\"true\"" if required else ""
    # Help text on every edit type (Contact Edit, 2026-10-09 — most CC edit screens carry help; the
    # Article is the exception). Input keeps it as its own help line; every other type gets the same
    # line under the control. On a screen with the "Show help" switch it is hidden until switched on
    # (FieldRow.js / FieldRow.css).
    # Field note (U7): always visible, under the control and above any help; announced first.
    note_ids = [f"{fid}-note"] if note else []
    note_html = field_note(f"{fid}-note", note) if note else ""
    described_ids = note_ids + ([f"{fid}-help"] if help_text and not error else [])
    described = f' aria-describedby="{" ".join(described_ids)}"' if described_ids else ""
    if kind == "input":
        # A failed Save re-renders the field in Input's error state with the message as its help line
        # (code-first, 2026-10-05; Hub TASK-531782 Q3).
        msg = error or help_text
        help_html = (f'<span class="input__help{"" if error else " field-row__help"}" id="{fid}-help">{e(msg)}</span>'
                     if msg else "")
        desc_ids = note_ids + ([f"{fid}-help"] if msg else [])
        desc = f' aria-describedby="{" ".join(desc_ids)}"' if desc_ids else ""
        invalid = ' aria-invalid="true"' if error else ""
        ctl = f'''<div class="input{" input--error" if error else ""}">
              <div class="input__wrap"><input id="{fid}" type="text" class="input__control" value="{e(value)}"{reqattr}{desc}{invalid}></div>
              {note_html}{help_html}
            </div>'''
    elif kind == "select":
        placeholder = not value or value == "Select..."
        shown = "Select..." if placeholder else value
        vcls = "sel__value sel__value--placeholder" if placeholder else "sel__value"
        ctl = f'''<div class="sel" data-sel>
              <button id="{fid}" class="sel__control" type="button" data-sel-trigger aria-haspopup="listbox"{described}>
                <span class="{vcls}">{e(shown)}</span>
                <span class="sel__chevron">{icon("chevron-down")}</span>
              </button>
              <ul class="sel__menu" role="listbox">
                {"".join(f'<li><button type="button" class="sel__menu-item{" sel__menu-item--selected" if o == shown else ""}" role="option">{e(o)}</button></li>' for o in (options or [shown]))}
              </ul>
            </div>'''
        # TODO(backend:RecordScreen): select options are the current value only (unless the field
        #   passes its own list, e.g. Priority 1–30) → option source per field
    elif kind == "textarea":
        paras = value if isinstance(value, list) else [value]
        ctl = f'''<div class="textarea">
              <textarea class="textarea__control" id="{fid}" rows="{8 if len(paras) > 1 else 4}"{described}>{PARA_SEP.join(e(p) for p in paras)}</textarea>
            </div>'''
    elif kind == "tagbox":
        items = "".join(f'''<li class="badge badge--neutral"><span>{e(t)}</span><button type="button" class="badge__close" aria-label="Remove {e(t)}">{icon("x")}</button></li>''' for t in tags)
        ctl = f'''<div class="tag-box" data-tag-box>
              <ul class="tag-box__tags" id="{fid}" aria-label="{e(label)}" data-empty="None selected"{described}>{items}</ul>
              {btn("Select", "secondary", "sm", attrs=f' data-tag-box-select="{modal}" aria-haspopup="dialog"')}
            </div>'''
    elif kind == "ordered":
        ctl = ordered_list(fid, label, tags or [], modal, described)
    elif kind == "media":
        ctl = media_picker(label)
    # ── New edit types (Article 10007, code-first — flagged for Figma 2026-09-29) ──
    elif kind == "checkbox":
        # The row label IS the checkbox's label (aria-labelledby) — repeating it beside the box read twice.
        ctl = f'''<label class="checkbox">
              <input type="checkbox" class="checkbox__input" id="{fid}" aria-labelledby="{fid}-label"{' checked' if value else ''}{described}>
              <span class="checkbox__indicator">{icon("check")}</span>
            </label>'''
    elif kind in ("date", "datetime"):
        ph = "Select date and time" if kind == "datetime" else "Select date"
        ctl = f'''<div class="datepicker" data-datepicker data-mode="single">
              <div class="input">
                <div class="input__wrap">
                  <input id="{fid}" class="input__control" type="text" readonly placeholder="{ph}" value="{e(value)}" data-datepicker-input aria-label="{e(label)}">
                  {icon("calendar", "datepicker__field-icon")}
                </div>
              </div>
            </div>'''
        # TODO(backend:RecordScreen) record-datetime: DatePicker picks a date only — the time half of
        #   Publish Start / End and Embargo End is not built yet → DatePicker + TimePicker pairing
    elif kind == "lookup":
        ctl = f'''<div class="field-row__lookup">
              <div class="input"><div class="input__wrap"><input id="{fid}" type="text" class="input__control" value="{e(value)}" readonly placeholder="{e(placeholder)}" data-selector-value></div></div>
              {btn("Select", "secondary", attrs=f' aria-haspopup="dialog" aria-label="Select {e(label)}"' + (f' data-selector-open="{modal}"' if modal else ' data-backend-todo="record-lookup"'))}
            </div>'''
    elif kind == "image":
        # One markup for filled and empty slots: the options are always rendered and CSS hides
        # them while the picker is empty, so choosing an image reveals them (designer, 2026-09-29).
        opts = value or {}
        align = opts.get("align")
        # Alignment is a SegmentedControl with icon + text (designer, 2026-09-29; was three radios):
        # the editor-standard alignment control, and 40px tall so it sits level with Width.
        segs = "".join(f'''<button class="seg-control__btn{' seg-control__btn--active' if a == align else ''}" type="button" role="radio" aria-checked="{'true' if a == align else 'false'}" data-value="{a}">{icon(ic)}<span class="seg-control__btn-label">{a}</span></button>'''
                       for a, ic in (("Left", "align-left"), ("Center", "align-center"), ("Right", "align-right")))
        if opts.get("alt_only"):
            # Thumbnails carry alt text only; caption, alignment and width are for content images
            # (designer, 2026-09-29).
            ctl = f'''<div class="field-row__image">
              {media_picker(label, IMG if opts.get("src") else None)}
              <div class="field-row__image-options field-row__image-options--single">
                {_mini_input("Alt text", opts.get("alt", ""), fid + "-alt")}
              </div>
            </div>'''
        else:
            ctl = f'''<div class="field-row__image">
                  {media_picker(label, IMG if opts.get("src") else None)}
                  <div class="field-row__image-options">
                    {_mini_input("Alt text", opts.get("alt", ""), fid + "-alt")}
                    {_mini_input("Caption", opts.get("caption", ""), fid + "-cap")}
                    <div class="field-row__image-option"><span class="input__label" id="{fid}-align">Alignment</span><div class="seg-control field-row__align" role="radiogroup" aria-labelledby="{fid}-align" data-seg-control>{segs}</div></div>
                    <div class="field-row__image-option"><span class="input__label">Width</span>{_mini_select(opts.get("width") or "100%")}</div>
                  </div>
                </div>'''
    elif kind == "rich":
        # TinyMCE, as the live CC runs it (RichTextEditor, designer 2026-09-29). The textarea holds
        # the field's HTML and stays the form value; without the CDN it is a plain textarea.
        html = "".join(f"<{t}>{e(x)}</{t}>" for t, x in value) if value else ""
        ctl = f'''<div class="textarea rich-text">
              <textarea class="textarea__control" id="{fid}" rows="10" data-rich-text>{e(html)}</textarea>
            </div>'''
    elif kind == "color":
        # ColorPickerInput, Editable form (2026-10-29; was display-only 2026-09-30): the hex is a text
        # field you can type or paste into, the swatch opens the native picker, Clear empties it to
        # "None" (the record falls back to its default). v1 parity: EditForm.cfm's 6-character colour
        # input + CheckForm.cfm (empty allowed, else 6 hex digits). ColorPickerInput.js.
        hexv = (value or "").upper()
        ctl = f'''<div class="color-picker-input color-picker-input--editable{"" if hexv else " color-picker-input--empty"}" data-color-input data-value="{e(hexv)}">
              <span class="color-picker-input__swatch"><span class="color-picker-input__swatch-inner"{f' style="background-color: {e(hexv)};"' if hexv else ''}></span><input type="color" class="color-picker-input__native" value="{e((hexv or '#000000').lower())}" aria-label="Pick {e(label)}" tabindex="-1"></span>
              <input type="text" class="color-picker-input__value" id="{fid}" value="{e(hexv)}" placeholder="None" spellcheck="false" autocomplete="off" aria-describedby="{fid}-error{f' {fid}-help' if help_text else ''}">
              <button type="button" class="color-picker-input__clear" aria-label="Clear {e(label)}">{icon("x")}</button>
            </div>
            <span class="input__help color-picker-input__error" id="{fid}-error" hidden>Enter a 6-digit hex colour, like #1A56DB, or leave it empty.</span>'''
    elif kind == "multimedia":
        # Multimedia — a MediaPicker slot whose Selector lists every media type (designer, 2026-09-29).
        ctl = media_picker(label, modal="modal-multimedia", placeholder="film")
    elif kind == "file":
        ctl = f'''<div class="media-picker">
              <span class="media-picker__thumb">{icon(file_icon)}</span>
              <div class="media-picker__actions">
                {btn("Choose file", "secondary", "sm", icon_left="upload", attrs=f' aria-label="Choose {e(label)}" data-backend-todo="record-media-file"')}
              </div>
            </div>'''
    elif kind == "static":
        # Read-only in edit (Order No., the customer — Order Edit, 2026-10-09): the value as text,
        # aligned like a checkbox row since there is no 40px control.
        ctl = f'<p class="field-row__static" id="{fid}"{described}>{e(value) if value else "-"}</p>'
    elif kind == "radio":
        # Radio group (Contact Type, Privacy Level, Gender — Contact Edit 2026-10-09): DS Radio, one
        # per option, in a row that wraps; the row label names the group.
        radios = "".join(f'''<label class="radio">
                <input type="radio" class="radio__input" name="{fid}"{' checked' if o == value else ''}{reqattr}>
                <span class="radio__indicator"></span>
                <span class="radio__label"><span class="radio__label-text">{e(o)}</span></span>
              </label>''' for o in (options or []))
        ctl = f'<div class="field-row__radios" role="radiogroup" aria-labelledby="{fid}-label"{described}>{radios}</div>'
    if note and kind != "input":
        ctl += note_html
    if help_text and kind != "input":
        ctl += f'<p class="input__help field-row__help" id="{fid}-help">{e(help_text)}</p>'
    lab_tag = "label" if kind in ("input", "textarea", "rich", "lookup", "date", "datetime", "color") else "span"
    lab_for = f' for="{fid}"' if kind in ("input", "textarea", "rich", "lookup", "date", "datetime", "color") else f' id="{fid}-label"'
    row_mods = "field-row field-row--edit" + (" field-row--check" if kind in ("checkbox", "radio", "static") else "")
    if help_text:
        row_mods += " field-row--has-help"
    if note:
        row_mods += " field-row--has-note"
    label_html = f'<{lab_tag} class="field-row__label"{lab_for}>{e(label)}{req}</{lab_tag}>'
    return f'''<div class="{row_mods}"{attrs}>
            {label_html}
            <div class="field-row__value">{ctl}</div>
          </div>'''


def _mini_input(label, value, fid):
    return f'''<div class="input">
                  <label class="input__label" for="{fid}">{e(label)}</label>
                  <div class="input__wrap"><input id="{fid}" type="text" class="input__control" value="{e(value)}"></div>
                </div>'''


def _mini_select(value):
    return f'''<div class="sel" data-sel>
                  <button class="sel__control" type="button" data-sel-trigger aria-haspopup="listbox"><span class="sel__value">{e(value)}</span><span class="sel__chevron">{icon("chevron-down")}</span></button>
                  <ul class="sel__menu" role="listbox">{''.join(f'<li><button type="button" class="sel__menu-item{" sel__menu-item--selected" if w == value else ""}" role="option">{w}</button></li>' for w in ("100%", "75%", "66%", "50%", "33%", "25%"))}</ul>
                </div>'''


# ── RecordSection ────────────────────────────────────────────────────
def prompt_modifier(pid, title, fills, prompt, outputs):
    """PromptModifier (code-first, designer 2026-09-29) — the section's AI prompt: a one-line
    preview + Generate always visible; Edit prompt discloses the prompt textarea and Copy.
    `outputs` are the MOCK results Generate writes into the section's fields, in order."""
    import json
    return f'''<div class="prompt-modifier" data-prompt-modifier data-outputs="{e(json.dumps(outputs))}">
            <div class="prompt-modifier__head">
              <span class="prompt-modifier__icon">{icon("sparkles")}</span>
              <div class="prompt-modifier__text">
                <p class="prompt-modifier__title">{e(title)}<span class="prompt-modifier__fills">{e(fills)}</span></p>
                <p class="prompt-modifier__preview" data-prompt-preview>{e(prompt)}</p>
              </div>
              <div class="prompt-modifier__actions">
                {btn("Edit prompt", "tertiary", "sm", icon_left="chevron-down", attrs=f' aria-expanded="false" aria-controls="{pid}-body" data-prompt-toggle')}
                {btn("Generate", "secondary", "sm", icon_left="sparkles", attrs=' data-prompt-generate data-backend-todo="record-prompt-generate"')}
              </div>
            </div>
            <div class="prompt-modifier__body" id="{pid}-body" hidden>
              <div class="textarea">
                <label class="input__label" for="{pid}-prompt">Prompt modifier</label>
                <textarea class="textarea__control" id="{pid}-prompt" rows="4" data-prompt-text>{e(prompt)}</textarea>
              </div>
              <div class="prompt-modifier__body-foot">
                <span class="prompt-modifier__hint">Sent with the article's content each time you generate.</span>
                {btn("Copy prompt", "tertiary", "sm", icon_left="copy", attrs=' data-prompt-copy')}
              </div>
            </div>
            <p class="prompt-modifier__status" data-prompt-status aria-live="polite" hidden><span data-prompt-status-text></span>{btn("Undo", "tertiary", "sm", icon_left="undo-2", attrs=' data-prompt-undo')}</p>
          </div>'''


def record_section(title, rows_html, mode, prompt="", description=None, action="", cls=""):
    sid = "sec-" + "".join(ch for ch in title.lower() if ch.isalnum())
    body_tag = "dl" if mode == "view" else "div"
    if mode == "view" and not prompt and not "".join(rows_html).strip():
        return ""   # every field empty: the section goes too (view screens hide empty fields)
    # description: per-section help text a workflow can set (code-first, 2026-10-05; TASK-531782 Q3).
    desc = f'<p class="record-section__description" id="{sid}-desc" data-backend-todo="record-section-help">{e(description)}</p>' if description else ""
    described = f' aria-describedby="{sid}-desc"' if description else ""
    head = (f'<div class="record-section__title-block"><h2 class="record-section__title" id="{sid}">{e(title)}</h2>{desc}</div>'
            if description else f'<h2 class="record-section__title" id="{sid}">{e(title)}</h2>')
    return f'''<section class="record-section{f" {cls}" if cls else ""}" aria-labelledby="{sid}"{described}>
          <div class="record-section__header">{head}{action}</div>
          <{body_tag} class="record-section__body">{prompt}{''.join(rows_html)}</{body_tag}>
        </section>'''


# ── FactPanel / FactList ─────────────────────────────────────────────
def count_chip(n, label):
    """A count beside a title sits in a neutral chip, not in running text (house rule; as Live
    Dashboard's "Online members 37"). `label` is what a screen reader hears, e.g. "48 notes"."""
    return f'<span class="badge badge--neutral" aria-label="{e(label)}">{e(n)}</span>'


def fact_panel(title, content, subtitle=None, badge=None, action=None, count=None):
    """count: (n, spoken label) — a neutral count chip after the title (2026-10-07)."""
    pid = "panel-" + "".join(ch for ch in title.lower() if ch.isalnum())
    sub = f'<p class="fact-panel__subtitle">{e(subtitle)}</p>' if subtitle else ""
    trail = ""
    if badge or action:
        b = f'<span class="badge badge--pill badge--success"><span class="badge__dot"></span><span>{e(badge)}</span></span>' if badge else ""  # Badge Type=Indicator (designer, 2026-09-28)
        trail = f'<div class="fact-panel__trailing">{b}{action or ""}</div>'
    return f'''<section class="fact-panel" aria-labelledby="{pid}">
          <div class="fact-panel__header">
            <div class="fact-panel__title-block"><h2 class="fact-panel__title" id="{pid}">{e(title)}{(" " + count_chip(*count)) if count else ""}</h2>{sub}</div>{trail}
          </div>
          {content}
        </section>'''


def fact_list(rows):
    out = []
    for label, v in rows:
        out.append(view_row(label, "tags" if isinstance(v, list) else "text", v, compact=True))
    return f'<dl class="fact-list">{"".join(out)}</dl>'


# ── Signal icon colours (demo only, 2026-10-07) ──────────────────────
# Live data draws each customer signal's own badge image; until then the demo's glyph circles take
# the accent SOLID scheme (accent-*-solid background, white accent-*-solid-fg glyph; Mark 2026-10-13,
# was the soft scheme) so the screens read as they will with real badges (designer). Only hues whose
# solid-fg is white in both themes: bright-teal, lime-radix and orange-radix are out. Fixed per glyph, so a signal is the same colour everywhere;
# assigned in this order so neighbouring signals differ. Lagoon first, blue last; red is left out
# because it reads as an error.
SIGNAL_HUES = ["lagoon", "jade", "violet-radix", "orange", "pink", "purple", "emerald", "indigo",
               "muted-teal", "green-radix", "dark-blue", "teal-radix", "mid-blue", "blue"]
_GLYPH_ORDER = ["briefcase", "repeat", "mail-open", "send", "notebook-pen", "file-text", "log-in", "eye",
                "search", "trophy", "calendar-check", "newspaper", "user-check", "map", "presentation",
                "badge-pound-sterling", "file-down", "messages-square", "flask-conical", "mail", "book-open", "download"]
GLYPH_HUE = {g: SIGNAL_HUES[i % len(SIGNAL_HUES)] for i, g in enumerate(_GLYPH_ORDER)}


def signal_hue(glyph):
    return "signal-icon signal-icon--" + GLYPH_HUE.get(glyph, "lagoon")


# ── RecordList (code-first, Contact view 2026-10-07) ─────────────────
def record_list(items, empty, more=None, todo=None, timeline=False):
    """A sidebar list of record rows: timeline events, tasks, notes, opportunities. Each item is
    (title, meta, trailing_html): the title in text ink, a meta line in contrast ink, and an
    optional trailing value or badge. `more` adds a foot line such as "58 more events"."""
    if not items:
        return f'<p class="fact-panel__empty">{e(empty)}</p>'
    def lead(it):
        # Optional 4th element: a Lucide glyph for the row's icon circle (a customer signal's stand-in
        # for its badge image, as the Customer signals AvatarGroup draws them).
        g = it[3] if len(it) > 3 else None
        return f'<span class="avatar avatar--size-2 avatar--placeholder record-list__icon {signal_hue(g)}" aria-hidden="true">{icon(g)}</span>' if g else ""
    if timeline:
        # Trail layout (Flowbite Timeline, designer 2026-10-07): the time sits above the title, and the
        # icons ride a line that runs down the list (CSS); no dividers between events.
        rows = "".join(f'<li class="record-list__item">{lead(it)}<div class="record-list__main"><p class="record-list__meta">{e(it[1])}</p>'
                       f'<p class="record-list__title">{e(it[0])}</p></div>{it[2] or ""}</li>' for it in items)
    else:
        rows = "".join(f'<li class="record-list__item">{lead(it)}<div class="record-list__main"><p class="record-list__title">{e(it[0])}</p>'
                       f'<p class="record-list__meta">{e(it[1])}</p></div>{it[2] or ""}</li>' for it in items)
    attr = f' data-backend-todo="{todo}"' if todo else ""
    cls = "record-list record-list--timeline" if timeline else "record-list"
    foot = f'<p class="record-list__more">{e(more)}</p>' if more else ""
    ring = " data-ring-surface" if timeline else ""   # icon ring = the card's colour (AvatarGroup.js)
    return f'<ol class="{cls}"{attr}{ring}>{rows}</ol>{foot}'


# ── ViewerItem / ViewerList ──────────────────────────────────────────
SIGNALS_SHOWN = 5  # designer, 2026-10-07: five signals, then the "+N" counter (Figma 4057:2759 draws four)


def signal_group(signals):
    """Customer Signals as an Avatar Group (Figma 4057:2759): overlapping Size=2 circles with a
    surface/primary ring, then a "+N" counter that toggles the rest open and closed (AvatarGroup.js).
    Members are Avatar Type=Placeholder carrying the signal's glyph; live data puts each signal's
    own badge image in the circle instead."""
    if not signals:
        return ""
    def member(i, n, g):
        extra = ' data-avatar-group-extra hidden' if i >= SIGNALS_SHOWN else ""
        return (f'<span class="avatar avatar--size-2 avatar--placeholder {signal_hue(g)}" role="listitem" title="{e(n)}" '
                f'aria-label="{e(n)}"{extra}>{icon(g)}</span>')
    items = "".join(member(i, n, g) for i, (n, g) in enumerate(signals))
    rest = signals[SIGNALS_SHOWN:]
    if rest:
        names = ", ".join(n for n, _ in rest)
        more_label = f"Show {len(rest)} more: {names}"
        items += (f'<button type="button" class="avatar avatar--size-2 avatar--initials avatar-group__more" '
                  f'title="{e(names)}" aria-label="{e(more_label)}" aria-expanded="false" data-avatar-group-more '
                  f'data-names="{e(names)}" data-label-more="{e(more_label)}" data-label-less="Show fewer signals">'
                  f'<span class="avatar-group__more-count">+{len(rest)}</span>'
                  f'<i data-lucide="chevron-left" class="avatar-group__more-less" aria-hidden="true"></i></button>')
    # TODO(backend:RecordScreen): signal glyphs are Lucide stand-ins → each signal's Badge On image as <img alt="{name}">
    return (f'<div class="avatar-group avatar-group--wrap viewer-item__signals" role="list" aria-label="Customer signals" '
            f'data-backend-todo="record-viewer-signals">{items}</div>')


def viewer_item(name, role, time, companies, seed, signals=None):
    chips = "".join(chip(c) for c in companies)
    # The name links to the contact, but it is a name, not a call to action: it keeps the text
    # colour and only underlines on hover (brand teal is for CTA links only).
    return f'''<li class="viewer-item">
              <div class="avatar"><img class="portrait" src="https://i.pravatar.cc/64?u={seed}" alt=""></div>
              <div class="viewer-item__body">
                <div class="viewer-item__identity">
                  <div class="viewer-item__who"><p class="viewer-item__name"><a href="#" data-backend-todo="record-viewer-contact">{e(name)}</a></p><p class="viewer-item__role">{e(role)}</p></div>
                  <p class="viewer-item__time">{e(time)}</p>
                </div>
                <div class="viewer-item__companies">{chips}</div>
                {signal_group(signals)}
              </div>
            </li>'''


# Customer Signals show on Recent Viewers only (Hub TASK-531782, 2026-10-07) — not on the analytics panels.
SIGNALS = [("Webinar attendee", "presentation"), ("Newsletter reader", "mail-open"),
           ("Pricing page visitor", "badge-pound-sterling"), ("Downloaded a whitepaper", "file-down"),
           ("Event registrant", "calendar-check"), ("Forum contributor", "messages-square"),
           ("Repeat purchaser", "repeat"), ("Trial user", "flask-conical")]
VIEWERS = [("Simon Hassell", "Principal, Argutus Consulting", "5 days, 18hrs", ["Argutus", "Playbook Media Trading Company"], "simon", SIGNALS),
           ("David Delawa", "VP of Media, Ocean Media Group Ltd", "5 days, 18hrs", ["Ocean Media Group Ltd"], "david", SIGNALS[:2])]


def viewer_list(viewers=None, todo="viewers-add-to-contact-list", empty="No recent viewers yet."):
    viewers = VIEWERS if viewers is None else viewers
    if not viewers:
        # The live record can have no recent viewers — say so rather than show an empty list.
        return f'<p class="fact-panel__empty">{e(empty)}</p>'
    items = "".join(viewer_item(*v) for v in viewers)
    return f'''<div class="viewer-list">
            <ul class="viewer-list__items">{items}</ul>
            <!-- TODO(backend:RecordScreen): "Add to Contact List" → add these people to a contact list (list picker + POST) -->
            {btn("Add to Contact List", "secondary", "sm", attrs=f' data-backend-todo="{todo}"')}
          </div>'''


# ── AdvisoryItem / AdvisoryList ──────────────────────────────────────
ADVISORIES = [("No social sharelines entered", "Enter alternative versions of the title for visitors to easily share your content.", True),
              ("No topics selected", "Add topics and keywords so this article appears in related listings and search.", False),  # placeholder copy — Figma draws only the first description
              ("Use subheadings (H2, H3) in the Main Body", "Break the Main Body into sections with H2 and H3 headings to help readers and search engines scan it.", False)]  # placeholder copy


def advisory_item(i, title, desc, expanded):
    did = f"advisory-{i}"
    cls = "advisory-item advisory-item--expanded" if expanded else "advisory-item"
    body = f'<p class="advisory-item__description" id="{did}">{e(desc)}</p>' if desc else f'<p class="advisory-item__description" id="{did}" data-backend-todo="seo-advisory-detail"></p>'
    verb = "Hide details: " if expanded else "Show details: "
    return f'''<li class="{cls}">
              <div class="advisory-item__row">
                {icon("circle-alert", "advisory-item__icon")}
                <p class="advisory-item__title">{e(title)}</p>
                <button type="button" class="btn btn--secondary btn--xs btn--icon advisory-item__toggle" data-advisory-toggle aria-expanded="{'true' if expanded else 'false'}" aria-controls="{did}" aria-label="{verb}{e(title)}">{icon("plus", "advisory-item__plus")}{icon("minus", "advisory-item__minus")}</button>
              </div>
              {body}
            </li>'''


def advisory_list():
    # TODO(backend:RecordScreen): advisories + their descriptions come from the SEO health check → SEO health endpoint
    return '<ul class="advisory-list">' + "".join(advisory_item(i + 1, *a) for i, a in enumerate(ADVISORIES)) + '</ul>'


# ── PerformanceSummary ───────────────────────────────────────────────
def stat(title, value, colour, ico):
    return f'''<div class="stat-card stat-card--sm stat-card--{colour}">
                <div class="stat-card__icon-wrap">{icon(ico)}</div>
                <div class="stat-card__text"><p class="stat-card__title">{e(title)}</p><p class="stat-card__value">{e(value)}</p></div>
              </div>'''


PERF = {"impressions": "330", "consumed": "4.68", "bookmarked": "48",
        "accounts": ["Ocean Media Group", "Playbook Media", "Argutus"], "total": "89", "per_day": "4.68"}
# The Performance chart's series: one value per month, oldest first, matching the panel's "Last 12
# Months". A record's PERF can carry its own "series"; these default figures sum to the default total.
PERF_MONTHS = ["Nov", "Dec", "Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct"]
PERF_SERIES = {"impressions": [4, 6, 5, 7, 8, 6, 9, 8, 10, 9, 8, 9], "consumed": [2, 3, 2, 3, 4, 3, 4, 4, 5, 4, 3, 4]}


def performance_summary(canvas_id="perf-chart", perf=None):
    import json
    p = perf or PERF
    chips = "".join(chip(c, "secondary", "xs") for c in p["accounts"])
    series = p.get("series", PERF_SERIES)
    chart_data = json.dumps({"labels": PERF_MONTHS, "impressions": series["impressions"], "consumed": series["consumed"]})
    table_rows = "".join(f'<tr><td>{e(mo)}</td><td class="performance-summary__num">{i}</td><td class="performance-summary__num">{c}</td></tr>'
                         for mo, i, c in zip(PERF_MONTHS, series["impressions"], series["consumed"]))
    return f'''<div class="performance-summary">
            <div class="performance-summary__stats">
              {stat("Total Impressions", p["impressions"], "violet-radix", "chart-no-axes-combined")}
              <div class="performance-summary__stats-row">
                {stat("Consumed", p["consumed"], "indigo", "eye")}
                {stat("Bookmarked", p["bookmarked"], "jade", "book-open")}
              </div>
              <div class="performance-summary__accounts">
                <p class="performance-summary__accounts-heading">Top Account Impressions</p>
                <div class="performance-summary__account-chips">{chips}</div>
              </div>
            </div>
            <div class="performance-summary__chart">
              <div class="chart"><div class="chart__canvas"><canvas id="{canvas_id}" aria-label="Impressions and consumed per month, last 12 months" role="img"
                data-perf-series='{chart_data}'></canvas></div></div>
            </div>
            <details class="performance-summary__table"><summary>View as table</summary>
                <table class="table"><thead><tr><th>Month</th><th class="performance-summary__num">Impressions</th><th class="performance-summary__num">Consumed</th></tr></thead>
                <tbody>{table_rows}</tbody></table></details>
            <dl class="performance-summary__totals">
              <div class="performance-summary__total"><dt>Total Impressions</dt><dd>{e(p["total"])}</dd></div>
              <div class="performance-summary__total"><dt>Impression Per Day</dt><dd>{e(p["per_day"])}</dd></div>
            </dl>
            <!-- TODO(backend:RecordScreen): "View full analytics" → the record's analytics report URL -->
            <a class="performance-summary__link" href="#" data-backend-todo="performance-full-analytics"><span>View full analytics</span>{icon("arrow-right")}</a>
          </div>'''


# ── v1 analytics panels (code-first, designer 2026-10-05; Hub TASK-531782 Q1) ──
# v1 draws these six at the end of the Introduction section on View (LiveEditViewDisplay.cfm,
# AfcStandard/CC/*Include.cfm). Here they sit in the sidebar after Audit as a starting point for
# design, each built only from kit parts. v1 hides a panel that has no rows; so does the build.
CONVERSIONS = {  # 12-month series per type — v1's Registration / Purchase switch (user setting)
    "registration": {"total": "64", "per_day": "0.18", "rate": "1.94%",
                     "series": [2, 4, 3, 6, 5, 7, 4, 8, 6, 9, 5, 5]},
    "purchase": {"total": "17", "per_day": "0.05", "rate": "0.52%",
                 "series": [0, 1, 2, 1, 0, 2, 3, 1, 2, 2, 1, 2]},
}
CONVERTERS = [("Hannah Roe", "Purchase · Order 104821", "2 days", ["Ocean Media Group Ltd"], "hannah"),
              ("Tom Brierley", "Registration", "3 days, 4hrs", ["Playbook Media Trading Company"], "tom"),
              ("Priya Nair", "Purchase · Order 104790", "6 days", ["Argutus"], "priya")]
ITINERARY = [("Grace Okafor", "Head of Events, Argutus Consulting", "1 day, 2hrs", ["Argutus"], "grace"),
             ("Leo Martins", "Marketing Director, Ocean Media Group Ltd", "4 days", ["Ocean Media Group Ltd"], "leo")]
REFERRERS = [("linkedin.com/feed", "42"), ("google.com", "31"), ("news.ycombinator.com/item?id=41822", "12"),
             ("bing.com", "6"), ("t.co/x8Kq2LmA", "4")]
LINK_CLICKS = [("affino.com/pricing", "38"), ("affino.com/release-notes/9-0-11", "21"),
               ("docs.affino.com/orders-api", "14"),
               ("https://www.affino.com/events/advanced-seminar-2026/agenda?utm_source=newsletter&utm_medium=email", "6")]
CLICKERS = [("Simon Hassell", "affino.com/pricing", "5 days, 18hrs", ["Argutus"], "simon"),
            ("Hannah Roe", "docs.affino.com/orders-api", "6 days", ["Ocean Media Group Ltd"], "hannah")]


def converting_articles(canvas_id="conv-chart"):
    c = CONVERSIONS["registration"]
    switch = (f'<div class="seg-control seg-control--sm" role="radiogroup" aria-label="Conversion type" data-seg-control data-conv-switch>'
              f'<button class="seg-control__btn seg-control__btn--active" type="button" role="radio" aria-checked="true" data-value="registration">Registration</button>'
              f'<button class="seg-control__btn" type="button" role="radio" aria-checked="false" data-value="purchase">Purchase</button></div>')
    body = f'''<div class="performance-summary">
            <div class="performance-summary__stats">
              <div data-conv-stat="total">{stat("Conversions", c["total"], "violet-radix", "target")}</div>
              <div class="performance-summary__stats-row">
                <div data-conv-stat="per_day">{stat("Per Day", c["per_day"], "indigo", "calendar-days")}</div>
                <div data-conv-stat="rate">{stat("Per Impression", c["rate"], "jade", "percent")}</div>
              </div>
            </div>
            <div class="performance-summary__chart">
              <div class="chart"><div class="chart__canvas"><canvas id="{canvas_id}" aria-label="Conversions per month, last 12 months" role="img"></canvas></div></div>
            </div>
          </div>'''
    # TODO(backend:RecordScreen) record-analytics-conversions: Converting Articles → per-type totals + 12-month series (AppUser/OrderConvertingStandardItem)
    return fact_panel("Converting Articles", body, subtitle="Last 12 Months", action=switch).replace(
        '<section class="fact-panel"', '<section class="fact-panel" data-backend-todo="record-analytics-conversions"', 1)


def ranked_table(caption, col, rows, todo, count="Clicks"):
    trs = "".join(f'<tr><td class="record-screen__cell-truncate" title="{e(k)}">{e(k)}</td><td class="table__cell--right">{e(v)}</td></tr>' for k, v in rows)
    return f'''<!-- TODO(backend:RecordScreen): {e(caption)} rows → {todo} -->
          <div class="table-wrap" data-backend-todo="{todo}"><div class="table-wrap__scroll"><table class="table" aria-label="{e(caption)}">
            <thead><tr><th scope="col">{e(col)}</th><th scope="col" class="table__cell--right">{e(count)}</th></tr></thead>
            <tbody>{trs}</tbody>
          </table></div></div>'''


def referring_urls():
    internal = ('<label class="checkbox"><input type="checkbox" class="checkbox__input" data-backend-todo="record-analytics-referrers">'
                f'<span class="checkbox__indicator">{icon("check")}</span>'
                '<span class="checkbox__label"><span class="checkbox__label-text">Show internal URLs</span></span></label>')
    link = ('<a class="performance-summary__link" href="#" data-backend-todo="record-analytics-referrers">'
            f'<span>Referral analysis</span>{icon("arrow-right")}</a>')
    body = ranked_table("Referring URLs", "Referrer", REFERRERS, "record-analytics-referrers", count="Visits") + internal + link
    return fact_panel("Referring URLs", body)


def link_clicks():
    # v1 shows one column per month for 12 months — too wide for the sidebar, so this shows the
    # 12-month total per link (deviation; the monthly grid belongs in full analytics).
    return fact_panel("Link Clicks", ranked_table("Link clicks", "Link", LINK_CLICKS, "record-analytics-link-clicks"), subtitle="Last 12 Months")


def recent_clicks():
    opts = ["All links"] + [l for l, _ in LINK_CLICKS]
    def opt(i, o):
        on = i == 0
        cls = "sel__menu-item sel__menu-item--selected" if on else "sel__menu-item"
        sel = ' aria-selected="true"' if on else ""
        return f'<li><button type="button" class="{cls}" role="option" title="{e(o)}"{sel}><span class="sel__menu-text">{e(o)}</span>{icon("check") if on else ""}</button></li>'
    menu = "".join(opt(i, o) for i, o in enumerate(opts))
    flt = f'''<div class="sel" data-sel data-backend-todo="record-analytics-recent-clicks-filter">
            <label class="sel__label" for="recent-clicks-link">Link</label>
            <button id="recent-clicks-link" class="sel__control" type="button" data-sel-trigger>
              <span class="sel__value">All links</span><span class="sel__chevron">{icon("chevron-down")}</span>
            </button>
            <ul class="sel__menu" role="listbox">{menu}</ul>
          </div>'''
    return fact_panel("Recent Clicks", flt + viewer_list(CLICKERS, "record-analytics-people"))


def analytics_panels(seminar=True):
    out = [converting_articles(),
           fact_panel("Recent Conversions", viewer_list(CONVERTERS, "record-analytics-people"))]
    if seminar:  # v1: Advanced Seminar only (ContentTypeCode 17)
        out.append(fact_panel("Added to Itinerary", viewer_list(ITINERARY, "record-analytics-people"),
                              subtitle="Advanced Seminar only"))
    out += [referring_urls(), link_clicks(), recent_clicks()]
    return "".join(out)


# ── Sidebar ──────────────────────────────────────────────────────────
FACTS = {
    "Record": [("Article Code", "626353"), ("Batch Reference", "—")],
    "Meta Information": [("Publisher", "Affino"), ("Creator", ["Markus Karlsson"]), ("Rights", "Markus Karlsson"),
                         ("Date", "17:03 02 September 2026"), ("Language", "English")],
    "Index Status": [("Site Search", "03/09/2026 08:32"), ("Affino.com Assistant", "03/09/2026 08:33")],
    "Audit": [("Created", "02/09/2026 17:03"), ("Created by", ["Markus Karlsson"]), ("Last updated", "03/09/2026 08:32"),
              ("Last updated by", ["Luis Montiel"]), ("Last view", "22/09/2026 03:21"), ("Impressions", "89")],
}


def sidebar(canvas_id="perf-chart", facts=None, perf=None, viewers=None, analytics=False):
    facts = facts or FACTS
    expand = '<button type="button" class="btn btn--secondary btn--xs" data-advisory-expand-all aria-expanded="false"><span>Expand all</span></button>'
    return "".join([
        fact_panel("Performance", performance_summary(canvas_id, perf), subtitle="Last 12 Months", badge="LIVE"),
        fact_panel("Recent Viewers", viewer_list(viewers)),
        fact_panel("Record", fact_list(facts["Record"])),
        fact_panel("SEO Health", advisory_list(), action=expand),
        fact_panel("Meta Information", fact_list(facts["Meta Information"])),
        fact_panel("Index Status", fact_list(facts["Index Status"])),
        fact_panel("Audit", fact_list(facts["Audit"])),
        analytics_panels() if analytics else "",
    ])


# ── Record content (Article) ─────────────────────────────────────────
TITLE = "Affino 9.0.11.25 - The Refinement Update"
INTRO = ("Affino 9.0.11.25, The Refinement Update, puts the work into the platform you already run: exports and reports "
         "that finish on real data, screens that hold your place as you move through them, sharper defences in front of "
         "your site, a one-tap unsubscribe for your recipients, and a new Orders API your other systems can read.")
ENTRY = ["Affino 9.0.11.25, The Refinement Update, puts the work into the platform you already run. Exports and reports "
         "finish on real data, screens hold your place as you move through them, the defences in front of your site are "
         "sharper, and your recipients get a one-tap unsubscribe.",
         "Five headline updates lead the release. We rebuilt more than twenty exports this release, spanning content, "
         "commerce, subscriptions, CRM, analytics, ad serving, events, and messaging, along with the listings and reports "
         "behind them."]
PAGE_DESC = ("Exports and reports that finish on real data, screens that hold your place, sharper defences against bots "
             "and spoofing, a one-tap unsubscribe your recipients can actually find, and a new Orders API.")


def view_sections():
    return "".join([
        record_section("Navigation", [view_row("Zone", "tags", ["Affino"]), view_row("Section", "tags", ["Affino Social Commerce Blog"]),
                                      view_row("Sort Order", "text", "1"), view_row("Multi Display", "tags", ["Coronavirus Hub", "AI", "Insight & Blogs"]),
                                      view_row("Priority", "text", "-")], "view"),
        record_section("Introduction", [view_row("Title", "text", TITLE), view_row("Screen Name", "text", "affino-901125-the-refinement-update"),
                                        view_row("Alt Title", "text", "-"), view_row("Thumbnail", "media")], "view"),
        record_section("Main Body", [view_row("Alignment", "text", "Center"), view_row("Main Image", "media"),
                                     view_row("Blog Intro", "paragraph", INTRO), view_row("Blog Entry", "paragraph", ENTRY)], "view"),
        record_section("Topics", [view_row("Category Topic", "tags", ["Affino"]),
                                  view_row("Topic & Keywords", "tags", ["Affino Social Commerce Blog", "Affino", "Saas"])], "view"),
        record_section("SEO", [view_row("Page Title", "text", TITLE), view_row("Page Description", "paragraph", PAGE_DESC)], "view"),
        record_section("Social", [view_row(f"Shareline {i}", "text", "-") for i in (1, 2, 3)], "view"),
    ])


def edit_sections():
    return "".join([
        record_section("Navigation", [edit_row("Zone", "select", "Affino", required=True), edit_row("Section", "select", "Affino Social Commerce Blog", required=True),
                                      edit_row("Sort Order", "input", "1"),
                                      edit_row("Multi Display", "tagbox", tags=["Coronavirus Hub", "AI", "Insight & Blogs"], modal="modal-multi-display"),
                                      edit_row("Priority", "select", "")], "edit"),
        record_section("Introduction", [edit_row("Title", "input", TITLE, required=True),
                                        edit_row("Screen Name", "input", "affino-901125-the-refinement-update", help_text="Used in the article URL."),
                                        edit_row("Alternative Title", "input", ""), edit_row("Thumbnail", "media")], "edit"),
        record_section("Main Body", [edit_row("Alignment", "select", "Center"), edit_row("Main Image", "media"),
                                     edit_row("Blog Intro", "textarea", INTRO), edit_row("Blog Entry", "textarea", ENTRY)], "edit"),
        record_section("Topics", [edit_row("Category Topic", "select", ""),
                                  edit_row("Topics and Keywords", "tagbox", tags=["Platform", "Release", "Security"], modal="modal-topics")], "edit"),
        record_section("SEO", [edit_row("Page Title", "input", TITLE), edit_row("Page Description", "textarea", PAGE_DESC)], "edit"),
        record_section("Social", [edit_row(f"Shareline {i}", "input", "") for i in (1, 2, 3)], "edit"),
    ])


# ── Multi Select Modal (FilterDropdowns Type=Multi Select Modal) ─────
SECTIONS_SOURCE = [("Coronavirus Hub", "", "Coronavirus Hub", "Affino"), ("AI", "", "AI", "Affino"), ("Insight & Blogs", "", "Insight & Blogs", "Affino"),
                   ("Commercial Hub", "", "Commercial Hub", "Affino"), ("Events", "", "Events", "Affino"), ("Affino Social Commerce Blog", "", "Blog", "Affino")]
TOPICS_SOURCE = [("Platform", "", "Topics", "Affino"), ("Release", "", "Topics", "Affino"), ("Security", "", "Topics", "Affino"),
                 ("Affino", "", "Topics", "Affino"), ("Saas", "", "Topics", "Affino"), ("Analytics", "", "Topics", "Affino")]


def facet_chip(name):
    """FilterItem (full slot set) as a Selector facet — Selector.js mounts its value checklist."""
    return f'''<div class="filter-item filter-item--empty filter-item--rounded" data-filter-name="{e(name)}" data-selector-facet>
          <button type="button" class="filter-item__clear" aria-label="Clear {e(name)} filter">{icon("x")}</button>
          <button type="button" class="filter-item__trigger" aria-haspopup="dialog" aria-expanded="false">{icon("plus", "filter-item__add")}<span class="filter-item__name">{e(name)}</span><span class="filter-item__sep" aria-hidden="true">·</span><span class="filter-item__values"></span>{icon("chevron-down", "filter-item__chevron")}</button>
        </div>'''


def multi_select_modal(mid, title, source):
    facets = "".join(facet_chip(f)
                     for f in ["Parent Section", "Channel", "Zone"])
    cb = lambda lbl: f'<label class="checkbox"><input type="checkbox" class="checkbox__input" aria-label="{e(lbl)}"><span class="checkbox__indicator">{icon("check")}</span></label>'
    rows = "".join(f'<tr><td>{cb("Select " + n)}</td><td>{e(n)}</td><td>{e(p) or "—"}</td><td>{e(c)}</td><td>{e(z)}</td><td><a class="filter-dropdowns__linkcell" href="#" aria-label="Open {e(n)}">{icon("external-link")}</a></td></tr>' for n, p, c, z in source)
    return f'''<div class="modal-overlay" id="{mid}" role="presentation" data-selector="multi">
    <div class="modal filter-dropdowns__modal" role="dialog" aria-modal="true" aria-labelledby="{mid}-title">
      <div class="modal__header">
        <h2 class="modal__title" id="{mid}-title">{e(title)}</h2>
        <button class="modal__close" type="button" aria-label="Close">{icon("x")}</button>
      </div>
      <div class="filter-dropdowns__facets filter-dropdowns__modal-facets">{selector_search(mid, "Search by name")}{facets}</div>
      <div class="filter-dropdowns__table-region modal__scroll">
        <div class="datatables"><div class="datatables__body">
          <table class="table">
            <thead><tr>
              <th class="datatables__col--tight">{cb("Select all")}</th>
              <th><button class="datatables__sort datatables__sort--active" type="button">Name {icon("chevrons-up-down")}</button></th>
              <th><button class="datatables__sort" type="button">Parent Section {icon("chevrons-up-down")}</button></th>
              <th><button class="datatables__sort" type="button">Channel {icon("chevrons-up-down")}</button></th>
              <th><button class="datatables__sort" type="button">Zone {icon("chevrons-up-down")}</button></th>
              <th class="datatables__col--tight" aria-label="Open"></th>
            </tr></thead>
            <tbody>{rows}</tbody>
          </table>
          {selector_empty()}
        </div></div>
      </div>
      <div class="modal__footer selector__footer">
        <span class="selector__status" data-selector-count aria-live="polite"></span>
        <button type="button" class="btn btn--secondary" data-modal-cancel>Cancel</button>
        <button type="button" class="btn btn--primary" data-filter-dropdowns-apply>Apply</button>
      </div>
    </div>
  </div>'''


# ── Edit states the design doesn't draw (code-first, 2026-10-05; Hub TASK-531782 Q3) ──
def alert(kind, ico, title, message="", body="", dismiss=False, attrs=""):
    msg = f'<span class="alert__message"> {e(message)}</span>' if message else ""
    close = f'<button type="button" class="alert__close" aria-label="Dismiss">{icon("x")}</button>' if dismiss else ""
    body_html = f'<div class="alert__body">{body}</div>' if body else ""
    role = "alert" if kind in ("danger", "warning") else "status"
    return f'''<div class="alert alert--{kind}" role="{role}"{attrs}>
          <div class="alert__header">
            <span class="alert__icon">{icon(ico)}</span>
            <div class="alert__text"><span class="alert__title">{e(title)}</span>{msg}</div>{close}
          </div>{body_html}
        </div>'''


def validation_summary(errors):
    """v1's "Warning!" box after a failed Save → Alert danger at the top of the main column, one
    link per failing field that jumps to it. The fields carry Input's error state themselves."""
    n = len(errors)
    items = "".join(f'<li><a href="#{fid}">{e(label)}</a>: {e(msg)}</li>' for label, msg, fid in errors)
    return alert("danger", "circle-alert", f"{n} field{'s' if n != 1 else ''} need{'' if n != 1 else 's'} attention.",
                 "Your changes have not been saved.", f'<ul class="alert__list">{items}</ul>',
                 attrs=' tabindex="-1" data-validation-summary data-backend-todo="record-validation-summary"')


def duplicates_modal(mid, matches):
    """Workflow duplicates check (CheckForDuplicatesYN) — a blocking yes/no after Save, so a dialog:
    the likely matches as links, then Cancel / Save anyway (v1: "Yes, continue")."""
    rows = "".join(f'''<li class="record-duplicates__item">
              <a href="ArticleView.html" data-keep-width>{e(t)}</a>
              <span class="record-duplicates__meta">{e(sec)} · {e(d)}</span>
            </li>''' for t, sec, d in matches)
    return f'''<div class="modal-overlay" id="{mid}" role="presentation" data-record-modal>
    <div class="modal" role="alertdialog" aria-modal="true" aria-labelledby="{mid}-title" aria-describedby="{mid}-desc">
      {_modal_head(mid, "Possible duplicates found")}
      <div class="modal__body">
        <p id="{mid}-desc">This article looks like {len(matches)} that already exist. Check them before you save another.</p>
        <ul class="record-duplicates">{rows}</ul>
      </div>
      <div class="modal__footer">
        <button type="button" class="btn btn--secondary" data-modal-cancel>Cancel</button>
        <!-- TODO(backend:RecordScreen) record-workflow-duplicates: matches are demo rows → the workflow's duplicate check on Save; Save anyway resubmits with the check acknowledged -->
        <button type="button" class="btn btn--primary" data-modal-cancel data-backend-todo="record-workflow-duplicates">Save anyway</button>
      </div>
    </div>
  </div>'''


def sector_modal(mid, sectors):
    """Recruitment Brief: pick the sector profile before the form (its fields depend on it). A modal
    of ActionCards, like Add a step — right for a handful; past ~6 sectors use the single Selector."""
    cards = "".join(f'''<a class="action-card action-card--chevron" href="#" data-modal-cancel data-backend-todo="record-sector-choose">
          <span class="action-card__text"><span class="action-card__title">{e(t)}</span><span class="action-card__desc">{e(d)}</span></span>
          {icon("chevron-right", "action-card__chevron")}
        </a>''' for t, d in sectors)
    return f'''<div class="modal-overlay" id="{mid}" role="presentation" data-record-modal>
    <div class="modal modal--sm" role="dialog" aria-modal="true" aria-labelledby="{mid}-title">
      {_modal_head(mid, "Choose a sector", "The brief's fields depend on the sector.")}
      <!-- TODO(backend:RecordScreen) record-sector-choose: demo sectors → RecruitmentSectorProfile list; the choice sets Form.SectorType and loads that sector's fields -->
      <div class="modal__body">{cards}</div>
    </div>
  </div>'''


# ── Delete confirm — Modal Type=Confirmation (2464:761), as the Modal demo draws it ──
def delete_confirm_modal(mid, noun, name):
    return f'''<div class="modal-overlay" id="{mid}" role="presentation">
    <div class="modal modal--confirm" role="alertdialog" aria-modal="true" aria-labelledby="{mid}-title" aria-describedby="{mid}-desc">
      <div class="modal__body">
        <div class="modal__icon-wrap">{icon("triangle-alert")}</div>
        <h2 class="modal__confirm-title" id="{mid}-title">Delete this {e(noun)}?</h2>
        <p class="modal__confirm-desc" id="{mid}-desc">“{e(name)}” will be permanently deleted. This cannot be undone.</p>
      </div>
      <div class="modal__footer">
        <button type="button" class="btn btn--secondary" data-modal-cancel>Cancel</button>
        <!-- TODO(backend:RecordScreen): Delete is mock (closes only) → v1 delete action for the article, then return to the listing -->
        <button type="button" class="btn btn--alert" data-modal-cancel data-backend-todo="record-delete">{icon("trash-2")}<span>Delete</span></button>
      </div>
    </div>
  </div>'''


# ── Selector (code-first, flagged for Figma 2026-09-29) ─────────────
# Four pickers, one pattern (src/cc/patterns/Selector): single / multi / media / sort. The multi
# mode IS the Multi Select Modal above (TagBox owns its Apply); Selector.js adds the search and
# the count to it, and owns the other three outright.
def selector_search(mid, placeholder):
    return f'''<div class="search search--sm selector__search">
          <span class="search__icon">{icon("search")}</span>
          <input class="search__input" type="search" placeholder="{e(placeholder)}" aria-label="{e(placeholder)}" aria-controls="{mid}-results" data-selector-search>
        </div>'''


def selector_empty():
    return f'<p class="selector__empty" data-selector-empty hidden>{icon("search-x")}<span>No matches. Try a different search.</span></p>'


def _modal_head(mid, title, sub=None):
    subline = f'<p class="modal__subtitle">{e(sub)}</p>' if sub else ""
    return f'''<div class="modal__header">
        <div class="modal__title-block"><h2 class="modal__title" id="{mid}-title">{e(title)}</h2>{subline}</div>
        <button class="modal__close" type="button" aria-label="Close">{icon("x")}</button>
      </div>'''


def single_select_modal(mid, title, source, noun="section", columns=("Name", "Parent Section", "Channel", "Zone"),
                        facets=("Parent Section", "Channel", "Zone"), search="Search by name", value=None, total=None):
    """Single select — click a row to choose it and close (designer, 2026-09-29).
    The current value is pinned to the top and ticked when the modal opens (Selector.js).
    Each source row is (name, *other columns); `value(row)` is what the field receives and what
    search matches (default: the name). The Article Step lookup passes "Step — Article", so a
    search matches either column and two same-named steps stay distinguishable."""
    value = value or (lambda r: r[0])
    facets = "".join(facet_chip(f) for f in facets)
    rows = "".join(f'''<tr class="selector__row" data-selector-item="{e(value(r))}">
              <td><button type="button" class="selector__pick" data-selector-pick>{icon("check", "selector__tick")}<span>{e(r[0])}</span></button></td>
              {"".join(f"<td>{e(c) or '—'}</td>" for c in r[1:])}</tr>''' for r in source)
    head = "".join(f"<th>{e(c)}</th>" for c in columns)
    more = (f'<div class="selector__more"><span class="selector__more-count">Showing {len(source)} of {total:,}</span></div>'
            if total else "")
    return f'''<div class="modal-overlay" id="{mid}" role="presentation" data-selector="single">
    <div class="modal filter-dropdowns__modal selector" role="dialog" aria-modal="true" aria-labelledby="{mid}-title">
      {_modal_head(mid, title, f"Choose one {noun}. Click a row to select it.")}
      <div class="filter-dropdowns__facets filter-dropdowns__modal-facets">{selector_search(mid, search)}{facets}</div>
      <div class="filter-dropdowns__table-region modal__scroll" id="{mid}-results">
        <div class="datatables"><div class="datatables__body">
          <table class="table selector__table{' selector__table--pair' if len(columns) == 2 else ''}">
            <thead><tr>{head}</tr></thead>
            <tbody>{rows}</tbody>
          </table>
          {selector_empty()}
        </div></div>
        {more}
      </div>
      <div class="modal__footer selector__footer">
        <span class="selector__status" data-selector-count aria-live="polite"></span>
        <button type="button" class="btn btn--tertiary" data-selector-clear>Clear selection</button>
        <button type="button" class="btn btn--secondary" data-modal-cancel>Cancel</button>
      </div>
    </div>
  </div>'''
    # TODO(backend:RecordScreen) selector-single-source: static rows → paged search over the field's source


GLYPH = {"image": "image", "video": "film", "document": "file-text", "audio": "file-audio"}


def media_select_modal(mid, title, items, total, apply_label="Use image"):
    import json
    """Media item selector — the Media Items listing's grid, as a picker. One pick, then Use image."""
    facets = "".join(facet_chip(f)
                     for f in ["Media Type", "Section", "Creator"])
    tiles = "".join(f'''<li class="selector__tile-item" data-selector-item="{e(t)}" data-facets="{e(json.dumps({"Media Type": f, "Section": sec, "Creator": who}))}">
            <button type="button" class="selector__tile" data-selector-pick aria-pressed="false" data-src="{e(u)}" data-icon="{GLYPH.get(fam, 'file')}" data-meta="{e(f)} · {e(d)}">
              <span class="selector__tile-media">{f'<img src="{e(u)}" alt="" loading="lazy">' if u else f'<span class="selector__tile-glyph">{icon(GLYPH.get(fam, "file"))}</span>'}<span class="selector__tile-check">{icon("check")}</span></span>
              <span class="selector__tile-text"><span class="selector__tile-name">{e(t)}</span><span class="selector__tile-meta">{e(f)} · {e(d)}</span></span>
            </button>
          </li>''' for t, u, f, d, sec, who, fam in items)
    return f'''<div class="modal-overlay" id="{mid}" role="presentation" data-selector="media">
    <div class="modal selector selector--media" role="dialog" aria-modal="true" aria-labelledby="{mid}-title">
      {_modal_head(mid, title)}
      <div class="filter-dropdowns__facets filter-dropdowns__modal-facets selector__toolbar">
        {selector_search(mid, "Search media")}{facets}
        <label class="checkbox selector__mine"><input type="checkbox" class="checkbox__input"><span class="checkbox__indicator">{icon("check")}</span><span class="checkbox__label"><span class="checkbox__label-text">My media</span></span></label>
        {btn("Upload", "secondary", "sm", icon_left="upload", attrs=' data-backend-todo="selector-media-upload"')}
      </div>
      <div class="selector__region modal__scroll" id="{mid}-results">
        <ul class="selector__grid" role="list">{tiles}</ul>
        <div class="selector__empty selector__empty--action" data-selector-empty hidden>
          {icon("image-off")}
          <p class="selector__empty-text">No media matches. Upload it, or try a different search or filter.</p>
          {btn("Upload", "primary", "sm", icon_left="upload", attrs=' data-backend-todo="selector-media-upload"')}
        </div>
        <div class="selector__more"><span class="selector__more-count">Showing {len(items)} of {total}</span>{btn("Load more", "secondary", "sm", attrs=' data-backend-todo="selector-media-source"')}</div>
      </div>
      <div class="modal__footer selector__footer">
        <span class="selector__status" data-selector-count aria-live="polite">Nothing selected</span>
        <button type="button" class="btn btn--secondary" data-modal-cancel>Cancel</button>
        <button type="button" class="btn btn--primary" data-selector-apply disabled>{e(apply_label)}</button>
      </div>
    </div>
  </div>'''
    # TODO(backend:RecordScreen) selector-media-source: 24 demo tiles → media search (filters + paging) and upload


def sort_order_modal(mid, title, section, items, current, noun="articles", this_label="This article",
                     jump_label="Jump to this article", find_label="Find an article"):
    """Sort order — drag by the grip (Edit Columns' handle), ↑ ↓ one place, ⤒ ⤓ to the ends, or
    type a position. Search narrows the list (drag pauses while it does). The record being edited
    is highlighted and scrolled into view on open (designer, 2026-09-29)."""
    n = len(items)
    rows = "".join(f'''<li class="selector__sort-row{' selector__sort-row--current' if code == current else ''}" data-selector-item="{e(t)}" data-sort-key="{code}">
            <span class="selector__grip" data-sort-grip title="Drag to reorder" aria-hidden="true">{icon("grip-vertical")}</span>
            <input class="selector__position" type="text" inputmode="numeric" value="{i}" aria-label="Position of {e(t)}, 1 to {n}" data-sort-position>
            {f'<span class="selector__sort-thumb"><img src="{e(u)}" alt="" loading="lazy"></span>' if u else ''}
            <span class="selector__sort-title">{e(t)}{f'<span class="badge badge--info badge--sm selector__this">{e(this_label)}</span>' if code == current else ''}</span>
            <span class="selector__sort-actions">
              {btn("Move to top", "tertiary", "sm", icon_left="arrow-up-to-line", icon_only=True, attrs=' data-sort-move="top"')}
              {btn("Move up", "tertiary", "sm", icon_left="arrow-up", icon_only=True, attrs=' data-sort-move="up"')}
              {btn("Move down", "tertiary", "sm", icon_left="arrow-down", icon_only=True, attrs=' data-sort-move="down"')}
              {btn("Move to bottom", "tertiary", "sm", icon_left="arrow-down-to-line", icon_only=True, attrs=' data-sort-move="bottom"')}
            </span>
          </li>''' for i, (code, t, u) in enumerate(items, 1))
    return f'''<div class="modal-overlay" id="{mid}" role="presentation" data-selector="sort" data-sort-this="{e(this_label)}">
    <div class="modal selector selector--sort" role="dialog" aria-modal="true" aria-labelledby="{mid}-title">
      {_modal_head(mid, title, f"{n} {noun} in {section}. Drag, use the arrows, or type a position.")}
      <div class="filter-dropdowns__facets filter-dropdowns__modal-facets selector__toolbar">
        {selector_search(mid, find_label)}
        {btn(jump_label, "tertiary", "sm", icon_left="locate-fixed", attrs=' data-sort-jump')}
      </div>
      <p class="selector__hint" data-sort-hint hidden>{icon("info")}<span>Dragging is paused while searching. The arrows and positions still work.</span></p>
      <div class="selector__region modal__scroll" id="{mid}-results">
        <ol class="selector__sort-list" data-sort-list>{rows}</ol>
        {selector_empty()}
      </div>
      <p class="selector__live" aria-live="polite" data-sort-live></p>
      <div class="modal__footer selector__footer">
        <span class="selector__status" data-selector-count></span>
        <button type="button" class="btn btn--tertiary" data-sort-reset>Reset</button>
        <button type="button" class="btn btn--secondary" data-modal-cancel>Cancel</button>
        <button type="button" class="btn btn--primary" data-selector-apply>Save order</button>
      </div>
    </div>
  </div>'''
    # TODO(backend:RecordScreen) selector-sort-order: order kept in the DOM → PUT the section's ordered item ids


def add_step_modal(mid="modal-add-step"):
    """Add a step — which type? (designer, 2026-09-30: a modal of cards, not the legacy chooser
    page). Two ActionCards (Right Chevron + description) link to the two Add screens. The
    Dynamic Form card is disabled when the article already has one (the legacy one-per-article
    rule) — RecordScreen.js applies that for the ?form=exists demo state."""
    def card(title, desc, href, key):
        return f'''<a class="action-card action-card--chevron" href="{href}" data-keep-width data-step-type="{key}">
          <span class="action-card__text"><span class="action-card__title">{e(title)}</span><span class="action-card__desc" data-step-desc>{e(desc)}</span></span>
          {icon("chevron-right", "action-card__chevron")}
        </a>'''
    return f'''<div class="modal-overlay" id="{mid}" role="presentation" data-record-modal>
    <div class="modal modal--sm" role="dialog" aria-modal="true" aria-labelledby="{mid}-title">
      {_modal_head(mid, "Add a step", "Select the type of step you want to add.")}
      <div class="modal__body">
        {card("Content Step", "Text, images and multimedia - the standard Article Step.", "ArticleStepContent.html", "content")}
        {card("Dynamic Form Step", "Places a Dynamic Form inside the article flow.", "ArticleStepForm.html", "form")}
      </div>
    </div>
  </div>'''
    # TODO(backend:RecordScreen) steps-add-form-limit: ?form=exists is a demo switch → the article's
    #   own "has a Dynamic Form Step" flag decides whether the Dynamic Form card is available


# ── StepsTable ───────────────────────────────────────────────────────
COLS = [("Order", True), ("Title", True), ("Type", True), ("Float", True), ("Design frame", False), ("Lookup", False),
        ("Created by", True), ("Publish start", True), ("Live", False)]


def step_detail(body_html):
    chips = "".join(f'<li class="step-detail__chip">{icon(i)}{e(t)}</li>' for i, t in [("image-off", "No step image"), ("image-off", "No presentation image"), ("film", "No multimedia")])
    return f'''<div class="step-detail">
                <ul class="step-detail__media" aria-label="Step media">{chips}</ul>
                <div class="step-detail__body">{body_html}</div>
                <a class="step-detail__link" href="#" data-backend-todo="steps-read-full">Read the full step {icon("arrow-right")}</a>
              </div>'''


# The static steps_table() was retired 2026-09-29: the steps table now runs on the listing engine.

import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__))


def _swap(src, old, new):
    assert old in src, f"anchor not found: {old[:60]!r}"
    return src.replace(old, new, 1)


def _articles_html():
    return open(_os.path.join(_HERE, "../ListingScreen/Articles.html"), encoding="utf-8").read()


def listing_datatable():
    ARTICLES = _articles_html()
    a = ARTICLES.index('        <div class="datatables datatables--orders"')
    b = ARTICLES.index("\n        </div>\n", a) + len("\n        </div>")
    block = ARTICLES[a:b]
    block = _swap(block, '<div class="datatables datatables--orders" data-backend-todo="listing-orders-rows">',
                 '<div class="datatables datatables--orders steps-table" data-steps-table data-backend-todo="steps-rows">')
    toggle = ('<span class="steps-table__details-toggle">\n'
              '                <button class="toggle toggle--xxs" type="button" role="switch" aria-checked="false" '
              'aria-labelledby="steps-details-label" data-steps-details><span class="toggle__track"><span class="toggle__knob"></span></span></button>\n'
              '                <span id="steps-details-label">Show details</span>\n'
              '              </span>\n              ')
    block = _swap(block, '<div class="dropdown cc-listing__columns"', toggle + '<div class="dropdown cc-listing__columns"')
    return block


def steps_listing():
    return f'''<!-- TODO(backend:RecordScreen) steps-rows: steps, paging and the step bodies are demo data (Hub article
             626347) → the article's steps endpoint. Column prefs / overflow mode ride on the listing's
             listing-column-prefs + listing-overflow-mode items. -->
      <div class="cc-listing" data-listing="article-steps">
{listing_datatable()}
      </div>'''



# ── Editable grid (edit screens, code-first 2026-10-09) ──────────────
def edit_grid(gid, title, columns, rows, help_text=None, attrs="", show_title=True):
    """An editable rows grid, as the live forms' include grids (Order Payment / Refund Details, Account
    subscriptions and event credits): a title, a DS Table whose cells are inputs (or text, for a
    column the row only displays), a Delete tick per row, then Add row / Delete selected, and the
    help line. columns: [(label, editable)]; rows: [[value per column]]. show_title=False when the grid
    is its section's only content (the section heading already names it). RecordScreen.js adds and
    deletes rows in memory."""
    def cell(v, label, editable):
        if not editable:
            return f"<td>{e(v) if v else '-'}</td>"
        return (f'<td><div class="input"><div class="input__wrap"><input type="text" class="input__control" '
                f'value="{e(v)}" aria-label="{e(label)}"></div></div></td>')
    def row(r):
        cells = "".join(cell(v, label, ed) for v, (label, ed) in zip(r, columns))
        return (f'<tr>{cells}<td class="datatables__col--tight"><label class="checkbox"><input type="checkbox" class="checkbox__input" '
                f'aria-label="Select row"><span class="checkbox__indicator">{icon("check")}</span></label></td></tr>')
    described = f' aria-describedby="{gid}-help"' if help_text else ""
    help_html = f'<p class="input__help field-row__help" id="{gid}-help">{e(help_text)}</p>' if help_text else ""
    return f'''<div class="edit-grid" id="{gid}" data-edit-grid{attrs}>
            {f'<h3 class="edit-grid__title" id="{gid}-title">{e(title)}</h3>' if show_title else ""}
            <div class="datatables"><div class="datatables__body"><table class="table" {f'aria-labelledby="{gid}-title"' if show_title else f'aria-label="{e(title)}"'}{described}>
              <thead><tr>{"".join(f"<th>{e(label)}</th>" for label, _ in columns)}<th aria-label="Delete"></th></tr></thead>
              <tbody>{"".join(row(r) for r in rows)}</tbody>
            </table></div></div>
            <div class="edit-grid__actions">
              {btn("Add row", "secondary", "sm", icon_left="plus", attrs=' data-edit-grid-add')}
              {btn("Delete selected", "tertiary", "sm", icon_left="trash-2", attrs=' data-edit-grid-delete')}
            </div>
            {help_html}
          </div>'''


OPEN_ALL_MIN = 9   # Open all / Close all shows above a rich grid with more than 8 rows (RecordScreen.js keeps in step)


def edit_grid_rows(gid, title, rows, help_text=None, show_title=True, level=3):
    """An editable grid whose rows hold more than a table line can (text areas, several lines of
    fields): each row is an Accordion item, Separated Cards, several open at once (code-first,
    2026-10-29; Cat's TASK-582521 build, Mark's review points c177732 / c178415 — Hub TASK-576528).
    The trigger carries only the row's name (and an Error badge straight after it); the panel holds
    the row's FieldRows, then Move up / down and the Select to delete tick at its foot, so no control
    sits inside the trigger. Rows start closed; a row with an error starts open.

    rows: [{"fields": [dict(label, kind, value, options, error)], "name": index of the field that
    names the row}]. RecordScreen.js opens / moves / adds / deletes rows in memory."""
    head_tag, row_tag = f"h{level}", f"h{level + 1 if show_title else level}"

    def row(i, r):
        rid = f"{gid}-r{i + 1}"
        fields = r["fields"]
        name_field = fields[r.get("name", 0)]
        name = name_field.get("value") or "New row"
        error = any(f.get("error") for f in fields)
        cells = []
        for j, f in enumerate(fields):
            html = edit_row(f["label"], f["kind"], f.get("value", ""), options=f.get("options"),
                            error=f.get("error"), fid=f"{rid}-{_slug(f['label'])}")
            if j == r.get("name", 0):   # the field the trigger's name follows as it is typed or picked
                html = html.replace('class="field-row__value"', 'class="field-row__value" data-edit-grid-row-name', 1)
            cells.append(html)
        badge = '<span class="badge badge--danger">Error</span>' if error else ""
        return f'''<div class="acc__item edit-grid__row{" acc__item--open" if error else ""}" data-edit-grid-row>
              <{row_tag} class="acc__heading">
                <button type="button" class="acc__trigger" id="{rid}-trigger" aria-expanded="{"true" if error else "false"}" aria-controls="{rid}-panel" data-acc-trigger>
                  <span class="edit-grid__row-title"><span class="edit-grid__row-name" id="{rid}-name">{e(name)}</span>{badge}</span>
                  <span class="acc__chevron">{icon("chevron-down")}</span>
                </button>
              </{row_tag}>
              <div class="acc__panel" id="{rid}-panel" role="region" aria-labelledby="{rid}-trigger">
                <div class="edit-grid__row-body">
                  {"".join(cells)}
                  <div class="edit-grid__row-foot">
                    <span class="edit-grid__row-move">
                      {btn(f"Move {name} up", "tertiary", "xs", icon_left="arrow-up", icon_only=True, attrs=' data-edit-grid-move="up"')}
                      {btn(f"Move {name} down", "tertiary", "xs", icon_left="arrow-down", icon_only=True, attrs=' data-edit-grid-move="down"')}
                    </span>
                    <label class="checkbox">
                      <input type="checkbox" class="checkbox__input" aria-describedby="{rid}-name" data-edit-grid-select>
                      <span class="checkbox__indicator">{icon("check")}</span>
                      <span class="checkbox__label"><span class="checkbox__label-text">Select to delete</span></span>
                    </label>
                  </div>
                </div>
              </div>
            </div>'''

    described = f' aria-describedby="{gid}-help"' if help_text else ""
    help_html = f'<p class="input__help field-row__help" id="{gid}-help">{e(help_text)}</p>' if help_text else ""
    title_html = f'<{head_tag} class="edit-grid__title" id="{gid}-title">{e(title)}</{head_tag}>' if show_title else ""
    toggle = btn("Open all", "tertiary", "sm", icon_left="chevrons-up-down", attrs=' data-edit-grid-open-all')
    labelled = f'aria-labelledby="{gid}-title"' if show_title else f'aria-label="{e(title)}"'
    return f'''<div class="edit-grid edit-grid--rows" id="{gid}" data-edit-grid data-edit-grid-rows>
            <div class="edit-grid__head">
              {title_html}
              <div class="edit-grid__toolbar"{"" if len(rows) >= OPEN_ALL_MIN else " hidden"}>{toggle}</div>
            </div>
            <div class="acc acc--separated edit-grid__rows" data-acc="multi" role="group" {labelled}{described}>
              {"".join(row(i, r) for i, r in enumerate(rows))}
            </div>
            <div class="edit-grid__actions">
              {btn("Add row", "secondary", "sm", icon_left="plus", attrs=' data-edit-grid-add')}
              {btn("Delete selected", "tertiary", "sm", icon_left="trash-2", attrs=' data-edit-grid-delete')}
            </div>
            {help_html}
            <div class="edit-grid__live" role="status" aria-live="polite"></div>
          </div>'''
    # TODO(backend:RecordScreen) record-edit-grid: rows are in memory only → they post with the form, in v1's row order


# ── StylePreview (code-first, 2026-10-29; Hub TASK-575540) ───────────
# Design Style / Design Frame open with a live preview drawn in the record's OWN CSS (v1:
# DC_DesignStyle.cfm's resizable DesignTable; DC_DesignFrameDef.cfm's Preview tab). Here it is a
# "Preview" RecordSection, first in the main column on View AND Edit (Mark, 2026-10-29), whose
# header carries a Desktop / Tablet / Mobile SegmentedControl and whose body is a sandboxed iframe:
# the client CSS lives inside it and can't restyle the Control Centre. StylePreview.js builds the
# sample (v1's own text), fits the frame's height, and on Edit pushes [data-preview-prop] fields in.
PREVIEW_WIDTHS = {"tablet": "768px", "mobile": "375px"}   # demo values — the site's Breakpoint Profile


def style_preview(kind, name, css, widths=None):
    widths = widths or PREVIEW_WIDTHS
    segs = "".join(f'''<button class="seg-control__btn{' seg-control__btn--active' if v == 'desktop' else ''}" type="button" role="radio" aria-checked="{'true' if v == 'desktop' else 'false'}" data-value="{v}">{icon(ic)}<span class="seg-control__btn-label">{label}</span></button>'''
                   for v, label, ic in (("desktop", "Desktop", "monitor"), ("tablet", "Tablet", "tablet"), ("mobile", "Mobile", "smartphone")))
    sid = "sec-preview"
    action = (f'<div class="seg-control style-preview__widths" role="radiogroup" '
              f'aria-label="Preview width" data-seg-control data-value="desktop">{segs}</div>')
    body = f'''<div class="style-preview" data-style-preview="{kind}" data-widths='{json.dumps(widths)}' data-thumb="{IMG}">
              <template data-style-preview-css>{css}</template>
              <iframe class="style-preview__frame" title="Preview of {e(name)}" sandbox="allow-same-origin" loading="lazy"></iframe>
            </div>'''
    # TODO(backend:RecordScreen) style-preview-css: the record's generated front-end CSS (the style's
    #   aos-DS<code>-* rules / the frame's rules) → GET per record; widths → the site's Breakpoint Profile
    return record_section("Preview", [body], "edit", action=action, cls="record-section--preview")


# ── NumericAnswers (code-first, 2026-10-29; Hub TASK-575540) ─────────
# AI Profile's metric layer (v1 AfcAI/CC/AIProfileMetricLayerInclude.cfm, TASK-354014 / 390334): the
# switch, the mapping's status, the generation prompt and how each spreadsheet column is being read.
# Read-only apart from the switch and the prompt — Markus (21 Aug): no JSON, no Generate / Apply; the
# profile Save works the mapping out and puts it into service, so saving IS the confirmation.
# Mark (2026-10-29): status = Badge row + Alerts; columns = collapsed Accordion + Table; prompt gets a
# "Use standard wording" button. NumericAnswers.js.
ML_STANDARD_PROMPT = ("You are mapping the column headings of a client's spreadsheets for numeric answering. For each "
                      "heading, decide whether it labels a row (a dimension) or holds a figure (a measure). For a measure, "
                      "give its unit and whether its values can be added up. Use only the headings provided.")


def numeric_answers(mode, s, fid="ml"):
    """s: dict(enabled, saved, layer: none|draft|confirmed, on, by, stale, last_index, prompt_moved,
    problems: [str], prompt, prompt_default, columns: [dict(header, source, words, concern)])."""
    rows = []
    switch_help = ("Answers questions about figures in spreadsheets by calculating from the data instead of "
                   "reading it as text. It stays dormant until the mapping is confirmed. Saved with the profile.")
    if mode == "edit":
        rows.append(edit_row("Numeric Data Answers", "checkbox", s.get("enabled", True), help_text=switch_help, fid=f"{fid}-enabled"))
    else:
        rows.append(view_row("Numeric Data Answers", "text", "On" if s.get("enabled", True) else "Off"))
    if not s.get("saved", True):
        rows.append(f'<p class="numeric-answers__note">The numeric data mapping can be set up once this profile has been saved.</p>')
        return record_section("Numeric Data", rows, mode)

    layer = s.get("layer", "none")
    tone, label, meta = {
        "confirmed": ("success", "Confirmed", f'on {e(s.get("on", ""))}' + (f' by {e(s["by"])}' if s.get("by") else "") + " · numeric answering is live"),
        "draft": ("warning", "Draft", "Saved, but not used for answering until it's confirmed"),
        "none": ("neutral", "No mapping yet", "Numeric answering is off for this profile"),
    }[layer]
    rows.append(f'''<div class="field-row field-row--{"edit" if mode == "edit" else "view"} field-row--check">
            <span class="field-row__label">Mapping</span>
            <div class="field-row__value"><p class="numeric-answers__status"><span class="badge badge--{tone}">{label}</span><span class="numeric-answers__meta">{meta}</span></p></div>
          </div>''')

    notices = []
    if s.get("stale"):
        last = s.get("last_index")
        notices.append(alert("warning", "triangle-alert", "The figures have not been rebuilt yet.",
                             f"This mapping was stored {s.get('on', '')}" + (f", and the data behind numeric answers was last built {last}" if last else ", and no indexing run has happened yet")
                             + ". Until this profile is reindexed, numeric answers still use the previous mapping."))
    if s.get("prompt_moved"):
        notices.append(alert("warning", "triangle-alert", "This mapping is older than the prompt.",
                             "The wording changed since the mapping was built, and the rebuild that should have followed didn't finish. "
                             "Save the profile again to retry it. Until then the figures are read using the previous wording."))
    blocking = [p for p in s.get("problems", []) if not p.startswith("Check:")]
    advice = [p[len("Check:"):].strip() for p in s.get("problems", []) if p.startswith("Check:")]
    if blocking:
        notices.append(alert("danger", "circle-alert", "This mapping can't be put into service yet.",
                             body="<ul class=\"alert__list\">" + "".join(f"<li>{e(p)}</li>" for p in blocking) + "</ul>"))
    if advice:
        notices.append(alert("warning", "info", "Worth checking with your spreadsheets in front of you.",
                             body="<ul class=\"alert__list\">" + "".join(f"<li>{e(p)}</li>" for p in advice) + "</ul>"))
    if notices:
        rows.append(f'<div class="numeric-answers__notices">{"".join(notices)}</div>')

    prompt = s.get("prompt") or ML_STANDARD_PROMPT
    is_default = s.get("prompt_default", True)
    state_badge = (f'<span class="badge badge--neutral" data-ml-prompt-state>{"Standard wording" if is_default else "Customised for this profile"}</span>')
    if mode == "edit":
        rows.append(f'''<div class="field-row field-row--edit field-row--has-help">
            <label class="field-row__label" for="{fid}-prompt">Generation Prompt</label>
            <div class="field-row__value numeric-answers__prompt" data-ml-prompt data-standard="{e(ML_STANDARD_PROMPT)}">
              <div class="numeric-answers__prompt-bar">{state_badge}{btn("Use standard wording", "tertiary", "sm", icon_left="rotate-ccw", attrs=' data-ml-standard' + (' hidden' if is_default else ''))}</div>
              <div class="textarea"><textarea class="textarea__control" id="{fid}-prompt" rows="6" spellcheck="false" aria-describedby="{fid}-prompt-help">{e(prompt)}</textarea></div>
              <p class="input__help field-row__help" id="{fid}-prompt-help">The instructions used to work out the mapping from this profile's spreadsheet headings. Keep the standard wording to pick up future improvements; change it when a client's data needs explaining.</p>
            </div>
          </div>''')
        # TODO(backend:RecordScreen) ml-prompt: save an empty override when the text equals the standard wording → the profile keeps tracking the standard prompt (AIProfile.MetricLayerPrompt)
    else:
        rows.append(f'''<div class="field-row field-row--view field-row--paragraph">
            <span class="field-row__label">Generation Prompt</span>
            <div class="field-row__value numeric-answers__prompt"><div class="numeric-answers__prompt-bar">{state_badge}</div><p class="numeric-answers__prompt-text">{e(prompt)}</p></div>
          </div>''')

    cols = s.get("columns", [])
    attention = [c for c in cols if c.get("concern")]
    clean = [c for c in cols if not c.get("concern")]
    summary = f'{len(cols)} spreadsheet column{"" if len(cols) == 1 else "s"} · {len(clean)} understood'
    need = f'<span class="badge badge--warning">{len(attention)} need{"s" if len(attention) == 1 else ""} a look</span>' if attention else ""

    def tr(c):
        flag = '<span class="badge badge--warning">Needs a look</span>' if c.get("concern") else ""
        how = f'<span class="numeric-answers__concern">{e(c["concern"])}</span>' if c.get("concern") else e(c["words"])
        return (f'<tr{" class=\"numeric-answers__row--attention\"" if c.get("concern") else ""}><td><span class="numeric-answers__col">{e(c["header"])}{flag}</span></td>'
                f'<td>{e(c["source"])}</td><td>{how}</td></tr>')
    body = (f'''<div class="table-wrap"><div class="table-wrap__scroll"><table class="table" aria-label="How each spreadsheet column is being read">
              <thead><tr><th scope="col">Column</th><th scope="col">Spreadsheet › Sheet</th><th scope="col">How it's read</th></tr></thead>
              <tbody>{"".join(tr(c) for c in attention + clean)}</tbody>
            </table></div></div>''' if cols else
            '<p class="numeric-answers__note">No spreadsheet columns found for this profile. Media sources must be indexed before figures can be read from them.</p>')
    rows.append(f'''<div class="acc numeric-answers__columns" data-acc="multi">
            <div class="acc__item">
              <h3 class="acc__heading">
                <button type="button" class="acc__trigger" id="{fid}-cols-trigger" aria-expanded="false" aria-controls="{fid}-cols-panel" data-acc-trigger>
                  <span class="numeric-answers__columns-title">How these spreadsheets are being read <span class="numeric-answers__meta">{summary}</span>{need}</span>
                  <span class="acc__chevron">{icon("chevron-down")}</span>
                </button>
              </h3>
              <div class="acc__panel" id="{fid}-cols-panel" role="region" aria-labelledby="{fid}-cols-trigger">{body}</div>
            </div>
          </div>''')
    # TODO(backend:RecordScreen) ml-layer: status, notices, prompt and columns come from AIProfile.cfc getMetricLayerData (EXISTS / CONFIRMED / CONFIRMEDDATE / CONFIRMEDBYNAME / STALE / LASTINDEX / PROMPTMOVED / PROBLEMS / PROMPT / PROMPTISDEFAULT / COLUMNS / STATS / LAYER); the column wording follows v1's aoMLDescribe
    return record_section("Numeric Data", rows, mode)


# ── Quick links (View screens, 2026-10-09) ───────────────────────────
# The live view header's "quick insight" row (CRMUserView.cfm / CRMAccountView.cfm): the record's X and
# LinkedIn when set, then a Google, ChatGPT and Perplexity search for it, and (accounts) its address on
# Google Maps. Brand marks are the live /AfcIcon/Affino SVGs, copied to img/quick-links/ — an approved
# exception to the Lucide-only icon rule (Mark, 2026-10-09). Each opens in a new tab.
QUICK = "../../../../img/quick-links/"


def quick_links(query, x=None, linkedin=None, address=None):
    from urllib.parse import quote_plus
    links = []
    if x:
        links.append(("x", f"X: {x}", "https://x.com/" + x.lstrip("@")))
    if linkedin:
        links.append(("linkedin", "LinkedIn page", linkedin))
    q = quote_plus(query)
    links += [("google", f"Search Google for {query}", f"https://www.google.com/search?q={q}"),
              ("chatgpt", f"Ask ChatGPT about {query}", f"https://chat.openai.com/?q={q}"),
              ("perplexity", f"Search Perplexity for {query}", f"https://www.perplexity.ai/search?q={q}")]
    if address:
        links.append(("map", f"Show {address} on Google Maps", f"https://maps.google.com/maps?q={quote_plus(address)}"))
    items = "".join(f'<li><a class="quick-links__link" href="{e(href)}" target="_blank" rel="noopener noreferrer" '
                    f'aria-label="{e(label)} (opens in a new tab)" title="{e(label)}">'
                    f'<img src="{QUICK}{key}.svg" alt="" width="24" height="24"></a></li>' for key, label, href in links)
    return f'<ul class="quick-links" aria-label="Quick links">{items}</ul>'
