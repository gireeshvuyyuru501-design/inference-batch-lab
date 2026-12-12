def padded(lengths, size):
    groups = [lengths[i:i+size] for i in range(0,len(lengths),size)]
    return sum(max(group)*len(group) for group in groups)


def run(data):
    lengths, size = data['tokens'], data['batch']
    if size < 1 or not lengths or min(lengths) < 1:
        raise ValueError("Use positive token counts and batch size")
    original = padded(lengths, size)
    grouped = padded(sorted(lengths, reverse=True), size)
    saved = round(100*(original-grouped)/original, 2)
    return dict(summary=f'{saved}% fewer padded token slots',
                metrics={'FIFO':original,'Length sorted':grouped,'Useful tokens':sum(lengths)},
                details=dict(batch_size=size, saved_slots=original-grouped,
                             assumption='Static batches with equal per-token cost'))
