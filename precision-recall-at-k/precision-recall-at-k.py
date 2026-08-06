def precision_recall_at_k(recommended, relevant, k):
    """
    Compute precision@k and recall@k for a recommendation list.
    """
    topk = recommended[:k]
    topk = set(topk)
    relevant = set(relevant)
    retrieved = relevant.intersection(topk)
    precision = len(retrieved)/k
    recall = len(retrieved)/len(relevant)
    return [precision,recall]

    
    # Write code here