import numpy as np
def perplexity(prob_distributions, actual_tokens):
    """
    Compute the perplexity of a token sequence given predicted distributions.
    """
    p = np.asarray(prob_distributions)
    a = np.asarray(actual_tokens)
    p = p[np.arange(p.shape[0]), a]
    p = -1/len(p) * (np.log(p)).sum()
    return np.exp(p)
    # Write code here