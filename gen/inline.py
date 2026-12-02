"""Links inside body copy.

Every paragraph on this site is escaped before it is written, which is correct
and stays correct. The side effect was that a link could not be put into a
sentence at all: an <a> written into a string arrived on the page as visible
markup. So the site had no inline links anywhere, and the internal-link
suggester produced sixty-six suggestions that could not be applied to a single
page. That was found only after building the thing that produces them.

One restricted form is allowed, written in the content files:

    'Used needles go into a [sharps container](/shop/clinic-disposal).'

The text is escaped first and the pattern matched against the escaped string, so
nothing in the copy can inject markup, and the path is constrained to a relative
path on this site.

A link to another site cannot be typed into the copy at all. It has to be named
in EXTERNAL below and referred to by that name:

    'A practice such as [Wound Care Solutions](ext:wound-care-solutions) ...'

That keeps every outbound link on the site in one short list that can be read
in a minute. A link out is a statement about who this business is willing to
send a reader to, so each one is added on purpose, with the reason beside it,
and a name that is not in the list fails the build.
"""

import html
import re

E = html.escape

LINKSTYLE = 'color:#1C4034;text-decoration:underline;text-underline-offset:2px'

_LINK = re.compile(r'\[([^\[\]]+)\]\((/[A-Za-z0-9\-/]*)\)')

# Every site this one links out to from body copy, and why.
EXTERNAL = {
 # A wound nurse practitioner in Wonthaggi, Victoria. Linked from the dressing
 # types guide at the point where the page says the choice of dressing belongs
 # to a clinician. Agreed as an exchange of links in December 2026, at her
 # suggestion, after she was sent the guide.
 'wound-care-solutions': 'https://www.woundcaresolutions.com.au/',
}

_EXT = re.compile(r'\[([^\[\]]+)\]\(ext:([a-z0-9\-]+)\)')


def _ext(m):
    key = m.group(2)
    if key not in EXTERNAL:
        raise KeyError('no outbound link named %r in inline.EXTERNAL' % key)
    return '<a href="%s" rel="noopener" style="%s">%s</a>' % (
        EXTERNAL[key], LINKSTYLE, m.group(1))


# What a half-written link looks like after escaping, so a typo is caught by a
# check rather than published as visible brackets.
LEFTOVER = re.compile(r'\]\(/|\]\(')


def EL(text):
    """Escape, then turn [label](/path) into a link."""
    out = _LINK.sub(
        lambda m: '<a href="%s" style="%s">%s</a>' % (m.group(2), LINKSTYLE, m.group(1)),
        E(text))
    return _EXT.sub(_ext, out)
