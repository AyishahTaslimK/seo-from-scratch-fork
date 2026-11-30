# Given - runs your flow.py on a five-page site until the ranks settle.

from flow import one_round

LINKS = {
    "home": ["plants", "guides"],
    "plants": ["home", "fern"],
    "guides": ["home", "care"],
    "fern": ["home", "plants"],
    "care": ["home", "fern"],
}


def settle(links, rounds=60):
    ranks = {page: 1 / len(links) for page in links}
    for _ in range(rounds):
        ranks = one_round(ranks, links)
    return ranks


if __name__ == "__main__":
    print("One round:")
    for page, rank in one_round({page: 1 / len(LINKS) for page in LINKS}, LINKS).items():
        print(f"  {page:8}{rank:.4f}")
    print("Settled:")
    for page, rank in sorted(settle(LINKS).items(), key=lambda item: -item[1]):
        print(f"  {page:8}{rank:.4f}")
