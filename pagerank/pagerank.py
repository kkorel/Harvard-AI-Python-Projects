import os
import random
import re
import sys
import random

DAMPING = 0.85
SAMPLES = 10000


def main():
    if len(sys.argv) != 2:
        sys.exit("Usage: python pagerank.py corpus")
    corpus = crawl(sys.argv[1])
    for data in corpus:
        print(data,corpus[data])
    ranks = sample_pagerank(corpus, DAMPING, SAMPLES)
    print(f"PageRank Results from Sampling (n = {SAMPLES})")
    for page in sorted(ranks):
        print(f"  {page}: {ranks[page]:.4f}")
    ranks = iterate_pagerank(corpus, DAMPING)
    print(f"PageRank Results from Iteration")
    for page in sorted(ranks):
        print(f"  {page}: {ranks[page]:.4f}")

def crawl(directory):
    """
    Parse a directory of HTML pages and check for links to other pages.
    Return a dictionary where each key is a page, and values are
    a list of all other pages in the corpus that are linked to by the page.
    """
    pages = dict()

    # Extract all links from HTML files
    for filename in os.listdir(directory):
        if not filename.endswith(".html"):
            continue
        with open(os.path.join(directory, filename)) as f:
            contents = f.read()
            links = re.findall(r"<a\s+(?:[^>]*?)href=\"([^\"]*)\"", contents)
            pages[filename] = set(links) - {filename}

    # Only include links to other pages in the corpus
    for filename in pages:
        pages[filename] = set(
            link for link in pages[filename]
            if link in pages
        )

    return pages


def transition_model(corpus, page, damping_factor):
    """
    Return a probability distribution over which page to visit next,
    given a current page.

    With probability `damping_factor`, choose a link at random
    linked to by `page`. With probability `1 - damping_factor`, choose
    a link at random chosen from all pages in the corpus.
    """
    prob = dict()
    l = len(corpus[page])
    prob[page] = (1 - damping_factor) / (l + 1)
    for pages in corpus[page]:
        prob[pages] = (damping_factor / l) + ((1 - damping_factor) / (l + 1))
    return prob

def sample_pagerank(corpus, damping_factor, n):
    """
    Return PageRank values for each page by sampling `n` pages
    according to transition model, starting with a page at random.

    Return a dictionary where keys are page names, and values are
    their estimated PageRank value (a value between 0 and 1). All
    PageRank values should sum to 1.
    """
    page = random.choice(list(corpus.keys()))
    sample_items = [page]

    for i in range(n-1):
        transition_probs = transition_model(corpus, page, damping_factor)
        next_page = random.choices(list(transition_probs.keys()), weights=transition_probs.values())[0]
        sample_items.append(next_page)
        page = next_page
            
    proportions = {}
    for item in sample_items:
        if item in proportions:
            proportions[item] += 1
        else:
            proportions[item] = 1
    for page in proportions:
        proportions[page] /= n
    return proportions            
    
def iterate_pagerank(corpus, damping_factor):
    """
    Return PageRank values for each page by iteratively updating
    PageRank values until convergence.

    Return a dictionary where keys are page names, and values are
    their estimated PageRank value (a value between 0 and 1). All
    PageRank values should sum to 1.
    """
    N = len(corpus) 
    PageRank = {page: 1 / N for page in corpus}

    while True:
        new_PageRank = {}
        for page in corpus:
            new_rank = (1 - damping_factor) / N
            for linking_page, linked_pages in corpus.items():
                if not linked_pages:
                    linked_pages = corpus.keys()
                if page in linked_pages:
                    new_rank += damping_factor * PageRank[linking_page] / len(linked_pages)
            new_PageRank[page] = new_rank

        if all(abs(new_PageRank[page] - PageRank[page]) < 0.001 for page in corpus):
            break
        
        PageRank = new_PageRank
    return PageRank    

if __name__ == "__main__":
    main()
