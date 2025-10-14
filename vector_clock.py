# vector_clock.py

class VectorClock:
    def __init__(self, node_id, initial_clock=None):
        self.node_id = node_id
        # Clock is a dictionary: {'NodeID': Counter}
        self.clock = initial_clock if initial_clock is not None else {self.node_id: 0}

    def increment(self):
        """Increments the local component of the vector clock."""
        self.clock[self.node_id] = self.clock.get(self.node_id, 0) + 1

    def update(self, other_clock):
        """Merges this clock with an external clock (received from a message)."""
        new_clock = self.clock.copy()
        
        # Merge all components by taking the maximum value for each node
        for node, time in other_clock.items():
            new_clock[node] = max(new_clock.get(node, 0), time)

        self.clock = new_clock

    def compare(self, other_clock_dict):
        """
        Compares this clock with another clock dictionary.
        Returns: 'happens-before (→)', 'concurrent (‖)', or 'equal (=)'
        """
        is_less = True  
        is_greater = True 
        
        all_nodes = set(self.clock.keys()) | set(other_clock_dict.keys())

        for node in all_nodes:
            self_time = self.clock.get(node, 0)
            other_time = other_clock_dict.get(node, 0)
            
            if self_time > other_time:
                is_less = False
            if self_time < other_time:
                is_greater = False

        if is_less and is_greater:
            return "equal (=)"
        elif is_less and not is_greater:
            return "happens-before (→)"
        elif is_greater and not is_less:
            # If self is greater than other, then 'other' happened-before 'self'
            return "happens-after (←)" 
        else:
            return "concurrent (‖)"

    def __repr__(self):
        return str({k: v for k, v in sorted(self.clock.items())})