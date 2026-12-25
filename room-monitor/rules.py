class LeftBehindRule:
    def __init__(self, wait=10, grace=2):
        self.wait = wait      # seconds the room must be empty
        self.grace = grace    # ignore brief missed detections of items
        self.reset()

    def reset(self):
        self.empty_since = None
        self.item_seen_at = None
        self.alerted = False

    def update(self, person, item, now):
        if person:
            self.reset()
            return False
        if self.empty_since is None:
            self.empty_since = now
        if item:
            self.item_seen_at = now
        item_present = (self.item_seen_at is not None
                        and now - self.item_seen_at <= self.grace)
        if (item_present and not self.alerted
                and now - self.empty_since >= self.wait):
            self.alerted = True
            return True
        return False