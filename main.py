import pandas as pd

p_cat = {
  "metal": 100/428,
  "plastic": 230/428,
  "organics": 73/428,
  "composites": 20/428,
  "toxic": 5/428
}

categories = ["metal", "plastic", "organics", "composites", "toxic"]
idx = {cat: i for i, cat in enumerate(categories)}

# P(label | category)
p_labcat_matrix = {
    "metal": {"metal": 0.8, "plastic": 0, "organics": 0, "composites": 0.2, "toxic": 0},
    "plastic": {"metal": 0, "plastic": 0.9, "organics": 0, "composites": 0.05, "toxic": 0.05},
    "organics": {"metal": 0, "plastic": 0, "organics": 0.6, "composites": 0, "toxic": 0.4},
    "composites": {"metal": 0, "plastic": 0, "organics": 0, "composites": 1, "toxic": 0},
    "toxic": {"metal": 0, "plastic": 0, "organics": 0, "composites": 0, "toxic": 1}
}

p_catlab_mat = [[0 for _ in categories] for _ in categories]
cost_mat = [[0 for _ in categories] for _ in categories]

COST=150

if __name__=="__main__":

    for label in categories:
        #denom: P(label) = sum of P(label | c) * P(c)
        p_label = sum(p_labcat_matrix[cat][label] * p_cat[cat] for cat in categories)        
        for cat in categories:
            if p_label > 0:
                p_catlab_mat[idx[cat]][idx[label]] = (p_labcat_matrix[cat][label] * p_cat[cat]) / p_label
            else:
                p_catlab_mat[idx[cat]][idx[label]] = 0

    df = pd.DataFrame(
        p_catlab_mat,
        index=categories,    # rows = actual category
        columns=categories   # columns = label
    )
    print("\nP(Category | Label); (rows=reality, columns=label)")
    print(df.round(4))

    for category in categories:
        for label in categories:
            if label==category:
                continue
            else:
                num_items = p_cat[category] * 428
                prob_label = p_labcat_matrix[category][label]  # P(label | category)
                cost_mat[idx[category]][idx[label]] = prob_label * num_items * COST

    df = pd.DataFrame(
        cost_mat,
        index=categories,    # rows = actual category
        columns=categories   # columns = label
    )

    print("\nCost in Dollars (rows=reality, columns=label)")
    print(df)
    print(f"Total Cost: ${df.sum().sum()} per day")
