# Gale–Shapley Stable Matching Algorithm
# Stable Marriage Problem: Equal number of males and females
# Males propose, females accept/reject based on preferences

def gale_shapley(men_prefs, women_prefs):
    # Initially all men are free
    free_men = list(men_prefs.keys())

    # Track engagements: woman -> man
    engaged = {}

    # Track which woman each man has proposed to
    proposals = {m: [] for m in men_prefs}

    while free_men:
        man = free_men.pop(0)                     # pick any free man
        prefs = men_prefs[man]

        # find the first woman he has not proposed to yet
        for woman in prefs:
            if woman not in proposals[man]:
                proposals[man].append(woman)

                # If woman is free → engage
                if woman not in engaged:
                    engaged[woman] = man
                else:
                    # Woman is currently engaged; check preference
                    current_partner = engaged[woman]
                    new_partner = man

                    # A woman prefers the partner appearing earlier in her list
                    if women_prefs[woman].index(new_partner) < women_prefs[woman].index(current_partner):
                        # She dumps the current partner
                        engaged[woman] = new_partner
                        free_men.append(current_partner)  # dumped man becomes free again
                    else:
                        # She rejects the new man → he remains free
                        free_men.append(new_partner)
                break

    return engaged


# -------------------------
# Example Input
# -------------------------

men_preferences = {
    "M1": ["W1", "W2", "W3"],
    "M2": ["W2", "W1", "W3"],
    "M3": ["W1", "W3", "W2"]
}

women_preferences = {
    "W1": ["M2", "M1", "M3"],
    "W2": ["M1", "M2", "M3"],
    "W3": ["M1", "M3", "M2"]
}

# Run the algorithm
result = gale_shapley(men_preferences, women_preferences)

# Display output
print("Stable Matchings:")
for woman, man in result.items():
    print(f"{man}  ↔  {woman}")
