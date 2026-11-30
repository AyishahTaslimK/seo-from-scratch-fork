# Day 2 - does a page answer its reader's questions?
#
# seolab.load_json("week4/briefs.json") is {page path: {"search", "reader", "questions"}}.
# Each question has "ask" and "options". Each option is a list of words. A sentence
# answers the question if it has EVERY word in at least ONE option.
#
#   sentences(html) -> list[str]
#       From <main>, or the whole page if there is no <main>. Take every <p> and <li> in
#       page order, and split its text after ".", "?" or "!" followed by a space. Leave
#       out empty sentences.
#
#   answer(html, question) -> str or None
#       The first sentence that answers the question. Use seolab.bench.words on both the
#       sentence and the option. A sentence that ends in "?" asks a question, so it can
#       never be an answer.
#
#   coverage(html, questions) -> dict
#       {"answered": [...], "missing": [...]}, with each question's "ask", in order.
#
#   words_before(html, question) -> int or None
#       How many words come before the answer: add up the words in every earlier sentence
#       (use split()). None if there is no answer.
#
# Why one sentence: a page with "water", "soil" and "dry" in three different places may
# never tell anyone what to do.
