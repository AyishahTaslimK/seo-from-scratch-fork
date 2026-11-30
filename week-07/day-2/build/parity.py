# Day 2 - what does the phone version leave out?
#
# Use the "mobile" and "desktop" versions from seolab.recorded.
#
#   types(html) -> set[str]
#       Every "@type" in the page's JSON-LD (<script type="application/ld+json">). A
#       script can hold one object, a list of objects, or an object whose "@graph" is a
#       list of objects. An "@type" may also be a list. Do not look inside any other
#       fields. If a script is not valid JSON, add "invalid JSON" to the set.
#
#   read(html, url) -> dict of sets
#       "title"       the title's text (an empty set if there is none)
#       "headings"    the text of every h1, h2 and h3 in <main>
#       "paragraphs"  the text of every <p> in <main>
#       "links"       the full URL of every <a> with an href in <main>
#       "types"       types(html)
#       If there is no <main>, use the whole page.
#
#   missing_on_mobile(mobile_html, desktop_html, url) -> dict
#       {part: [what desktop has and mobile does not, sorted]}. Leave out any part with
#       nothing missing.
#
# Text in a closed <details> is still in the HTML, so it is not missing. Text that only
# arrives after a tap is missing, because Google does not tap. Why check the phone
# first: Google uses the phone version of a page for indexing and ranking.
