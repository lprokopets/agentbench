def split_bill(total_cents, people):
    if people == 0:
        return []
    base, rem = divmod(total_cents, people)
    # rem people get base+1; largest amounts to lowest indexes
    return [base + 1] * rem + [base] * (people - rem)
