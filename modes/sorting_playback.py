"""Independent, rewindable timelines for the sorting visualizer."""


class SortingPlayback:
    def __init__(self, values, *algorithms):
        self.arrays = [list(values) for _ in algorithms]
        self.generators = [algorithm(arr) for algorithm, arr in zip(algorithms, self.arrays)]
        self.done = [False] * len(algorithms)
        self.history = [self._snapshot([None] * len(algorithms))]
        self.index = 0

    def _snapshot(self, events):
        return (tuple(tuple(a) for a in self.arrays), tuple(events), tuple(self.done))

    @property
    def current(self):
        return self.history[self.index]

    def previous(self):
        self.index = max(0, self.index - 1)
        return self.current

    def next(self):
        if self.index + 1 < len(self.history):
            self.index += 1
            return self.current
        if all(self.done):
            return self.current
        events = []
        for i, gen in enumerate(self.generators):
            event = None
            if not self.done[i]:
                try:
                    event = next(gen)
                except StopIteration:
                    self.done[i] = True
                    previous_event = self.history[-1][1][i]
                    if previous_event and previous_event[0] == 'limit':
                        event = previous_event
            events.append(event)
        self.history.append(self._snapshot(events))
        self.index += 1
        return self.current
